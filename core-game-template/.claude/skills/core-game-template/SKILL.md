---
name: core-game-template
description: Build and change game features in the CoreGameTemplate Unity project (namespace CoreGameTemplate.Runtime), a mobile game template wired with VContainer scopes (ApplicationScope, CrossSceneScope, BootstrapScope, MainMenuScope, GameScope, CurrencyScope, SettingsScope), SignalBus signals, Model/View/Mediator/Controller classes, PersistentData saves, Pool, PrimeTween, UniTask and SerializedDictionary. Use whenever the user wants to add or change a UI panel, popup, HUD widget, button, signal, scene, scope, model, persisted value, currency, level/tutorial/game-over flow, sound or music, settings toggle, ScriptableObject settings asset, or wants to plug one of the template's packages (AbilitySystem, SkillSystem, TopDownCharacterController, TaskManagement, DesignPatterns, Helpers, ProDebug, Pool, Utilities) into the game "the template way". Also use when debugging signals that are not declared or fire twice, VContainer resolve errors, entry points that never Initialize, panels that never show, saves that reset, the second Play session misbehaving (Domain Reload is disabled), StartupSceneLoader, build errors from editor-only code, or compile errors such as CS0234/CS0246 coming from package assemblies, and when the code references LifetimeScope, IContainerBuilder, DeclareSignal, RegisterSignalBus, SignalListener, MonoSignalListener, ChangeUIPanelSignal, UIPanelVo, UIPanelTypes, SceneID, PersistentDataServiceUtilities or the CoreGameTemplate.Runtime namespace.
---

# CoreGameTemplate

CoreGameTemplate is a Unity **project** (not a package) — repository root `CoreGameTemplate/`,
Unity project in `core-game-template/` (Unity 6000.7). All game code is in one assembly,
`CoreGameTemplate.Runtime` (`Assets/Scripts/Runtime`), plus `CoreGameTemplate.Editor`
(`Assets/Scripts/Editor`). It is a working vertical slice: Bootstrap (logo) → MainMenu (start +
shop panels) → Game (tutorial → in-game → game over win/fail) with currency, level index,
tutorial flag, audio and settings (music/sound/haptic) persisted on disk.

The building blocks:

| Concern | How the template does it |
|---|---|
| Dependency injection | VContainer `LifetimeScope`s, one per lifetime (application, cross-scene, scene, widget) |
| Messaging | One application-wide `SignalBus.Runtime.SignalBus`, signals are `readonly struct`s |
| Feature code | ModelViewMediatorController: `{X}Settings` (ScriptableObject) → `{X}Model` → `{X}View` → `{X}Mediator` → `{Action}Controller` |
| App flow / orchestration | `*Handler` classes (`SignalListener` entry points) that react to signals |
| Persistence | `PersistentDataServiceUtilities.Save/Load` with `*PersistentData` structs, inside the model |
| UI panels | `View` + `UIPanelVo` (`UIPanelTypes` + `CanvasGroup`), switched by `ChangeUIPanelSignal` |
| Tweens / async | PrimeTween (`TweenSettings<T>` in settings assets), UniTask (`UniTaskVoid` + `.Forget()`) |
| Inspector dictionaries | `AYellowpaper.SerializedCollections.SerializedDictionary<TKey, TValue>` |

Your job with this skill: put new code in the right scope, layer, folder and namespace; follow the
existing wiring exactly; never break the boot flow; and tell the user which editor steps remain
(prefabs, scene objects, settings assets, inspector references, enum-keyed dictionaries).

Read `references/architecture.md` before a non-trivial change (scopes, boot flow, signal
catalogue, persistence, UI panel system). Step-by-step recipes for common tasks are in
`references/recipes.md`; starting files are in `templates/` (placeholders in `templates/README.md`).

## Hard rules

1. **Know the scope tree and pick the narrowest scope that owns the feature.**
   ```
   ApplicationScope   (root; ---ProjectScopes--- prefab = VContainerSettings.RootLifetimeScope, never destroyed)
   └─ CrossSceneScope (same prefab; audio, settings model, currency, level, scene loading)
      ├─ BootstrapScope / MainMenuScope / GameScope   (---SceneScopes--- object in each scene)
      └─ CurrencyScope / SettingsScope                 (inside CurrencyView / SettingsView prefabs,
                                                        nested in every panel prefab → one per panel)
   ```
   Lives for the whole app → `CrossSceneScope` (or `ApplicationScope` for app services like pool,
   persistence, signal bus). Lives with one scene → that scene's scope. A reusable widget placed in
   several panels → its own small scope on the widget prefab, `parentReference` = `CrossSceneScope`.
   A child scope can resolve everything registered in its parents, never the other way around.
2. **Signals: declare once, in the scope that owns them, before anything uses them.**
   - Signals are `public readonly struct {Name}Signal` in `Signals/{Area}/{Area}Signals.cs`
     (namespace `CoreGameTemplate.Runtime.Signals.{Area}`), get-only properties set in a constructor.
   - Declare with the extension `builder.DeclareSignal<TSignal>()` (from
     `CoreGameTemplate.Runtime.Utilities.Extensions`) in the owning scope's `ControllerBindings`.
     It is idempotent (`HasDeclared` guard), so scene scopes may run again on scene reload.
   - `Subscribe`, `Unsubscribe` or `Fire` on an undeclared signal throws
     `InvalidOperationException: Signal 'X' has not been declared`. A signal fired from a scene
     scope but consumed in `CrossSceneScope` must be declared in `CrossSceneScope` (or higher).
   - `RegisterSignalBus()` is called **only** in `ApplicationScope`. Never `new SignalBus()` and
     never use the static `SignalBusUtilities` facade: it is a different bus.
   - Always write the bus type fully: `SignalBus.Runtime.SignalBus` (the namespace and class share
     a name; a bare `SignalBus` after `using SignalBus.Runtime;` is `CS0118`).
3. **Every `Subscribe`/`AddListener` has the matching `Unsubscribe`/`RemoveListener` with the same
   method** in the `false` branch of `SetSubscriptions(bool)`. No lambdas (they cannot be removed);
   if a parameter is needed, keep the created `UnityAction` in a dictionary as `SettingsMediator`
   does. Don't use `RemoveAllListeners()` (it removes other features' listeners too).
4. **Lifecycle comes from VContainer entry points.** Mediators implement
   `IInitializable, IDisposable` (`VContainer.Unity`, `System`) and are registered with
   `RegisterEntryPoint<T>().AsSelf()`; handlers derive from `SignalListener` (already
   `IInitializable, IDisposable`) and are registered the same way. Controllers are registered with
   `RegisterEntryPoint<T>().AsSelf()` too (project convention; they have no lifecycle of their own).
   Views are registered with `RegisterComponentInHierarchy<T>().AsSelf()` (scene scopes) or
   `RegisterInstance(serializedField).AsSelf()` (widget scopes); settings with
   `RegisterInstance(settings).AsSelf()`; models with `Register<T>(Lifetime.Singleton).AsSelf()`.
   Something registered but not as an entry point never gets `Initialize()`.
5. **Keep the layers in their lanes** (ModelViewMediatorController rules):
   View = serialized references + getters, no logic. Mediator = subscriptions only, routes view
   events and signals to controllers. Controller = one action (`Execute(params object[])`, cast
   arguments by index, document the order). Model = state + `LoadData`/`SaveData`, no scene
   objects. Handler = cross-feature flow reacting to signals (e.g. `GameHandler` turns
   `GameOverSignal` into audio + panel change + level increment). Controllers talk to other
   features only through signals.
6. **Persisted models follow the existing pattern.** Initialise defaults, then
   `try { LoadData(); } catch (Exception) { SaveData(); }` in the constructor; `SaveData()` after
   every change; key = `nameof(_field)`; the data is a `public struct {X}PersistentData` in
   `Data/ValueObjects/{Area}` serialised as JSON. Renaming the field or the struct's members loses
   existing saves. When a save holds a collection keyed by an enum, add missing keys from settings
   after loading (see `CurrencyModel.AddMissingCurrencies`) and read with `TryGetValue`.
   `PersistentDataServiceUtilities.Initialize()` runs in `ApplicationScope` — never call it again.
7. **UI panels switch through `ChangeUIPanelSignal(UIPanelTypes.X)`.** Every panel view has a
   `UIPanelVo` (type + `CanvasGroup`, `[RequireComponent(typeof(CanvasGroup))]`) and an
   `{X}PanelActivationController` that calls
   `View.UIPanelVo.CanvasGroup.ChangeUIPanelCanvasGroupActivation(type == View.UIPanelVo.UIPanelType)`.
   Panels are shown/hidden with the `CanvasGroup`, never `SetActive`/`View.Hide()` (the mediator
   must keep receiving signals). A new panel needs a new `UIPanelTypes` value **appended at the end**
   (enum values are serialized as integers in prefabs).
8. **Enums used as serialized keys or scene indices are append-only.** `UIPanelTypes`,
   `CurrencyTypes`, `SoundTypes`, `MusicTypes`, `SettingsTypes`, `AudioTypes` are keys of
   `SerializedDictionary` fields in assets/prefabs; `SceneID` values equal Build Settings indices
   (`SceneManager.LoadScene((int)sceneID)`). Reordering or inserting shifts every stored value.
   A new `SceneID` needs the scene added to Build Settings at the same index.
9. **Domain Reload is disabled** (Enter Play Mode Options on, no domain/scene reload). Static
   fields survive between Play sessions: reset them in a
   `[RuntimeInitializeOnLoadMethod(RuntimeInitializeLoadType.SubsystemRegistration)]` method (as
   `SignalBusContainerBuilderExtension` does) and unsubscribe static events.
10. **Editor-only code stays out of the runtime assembly's build.** Wrap `using UnityEditor;` and
    every editor API in `#if UNITY_EDITOR`; put editor tools in `Assets/Scripts/Editor`
    (`CoreGameTemplate.Editor`, Editor platform only).
11. **Assembly references.** `CoreGameTemplate.Runtime.asmdef` references assemblies by GUID
    (SerializedCollections, ModelViewMediatorController, PersistentData, Pool, PrimeTween,
    SignalBus, UniTask, TextMeshPro, Utilities, VContainer). To use another package (AbilitySystem,
    SkillSystem, TopDownCharacterController, TaskManagement, DesignPatterns, Helpers, ProDebug)
    add its runtime assembly to `references` (by name, e.g. `"AbilitySystem.Runtime"`, or select it
    in the asmdef inspector) — otherwise `CS0246`. Never edit packages under
    `Library/PackageCache`; they are read-only.
12. **Follow the project's code style**: `sealed` classes; `#region Fields / ReadonlyFields /
    Getters / Properities / Constructor / Core / Executes / SignalReceivers / ButtonReceivers /
    ViewReceivers / Bindings / Cycle`; `[SerializeField] private` camelCase fields with read-only
    getters; `_camelCase` private fields; expression bodies for one-liners; one class per file;
    folder = namespace (`Controllers/Game` → `CoreGameTemplate.Runtime.Controllers.Game`);
    `[CreateAssetMenu(menuName = "CoreGameTemplate/{Area}/{Name}")]` for settings; assets in
    `Assets/ScriptableObjects/{Area}`, prefabs in `Assets/Prefabs/{Area}`.

## Workflow

1. **Explore first.** Read the scope that will own the feature and one similar existing feature
   (e.g. `InGamePanelView` + `InGamePanelMediator` + its controllers for a new panel,
   `TutorialModel` for a persisted flag, `CurrencyHandler` for a cross-scene service). List the
   signals in `Signals/` before inventing a new one.
2. **Design the pieces.** Settings fields, model state (+ persisted struct), view references,
   signals (owner scope!), one controller per action, handler if the feature changes app flow.
3. **Write the files** from `templates/`. Check the files don't exist; never overwrite user code.
4. **Wire the scope** in the order the scope already uses (`ModelBindings` → `ControllerBindings`
   (declare signals here, before entry points that need them) → `MediationBindings` →
   `HandlerBindings`). Add `[SerializeField]` settings fields to the scope when needed.
5. **List the editor steps** for the user: create the settings asset (*Assets → Create →
   CoreGameTemplate → …*) and assign it on the scope; create/modify the prefab, add the View
   component, assign references and the `UIPanelVo` (type + `CanvasGroup`); add the prefab under
   `---UI---` (or the canvas prefab) of the right scene; fill enum-keyed dictionaries in assets
   (`Settings.Musics/Sounds`, `CurrencySettings.DefaultCurrencyValues`, view dictionaries).
6. **Verify** if a Unity Editor/CLI is available (see the `unity-cli` skill): compile, then play
   from Bootstrap (the `StartupSceneLoader` loads build index 0 on Play;
   *Tools → CoreGameTemplate → StartupSceneLoader* toggles it). Play twice in a row to catch
   static state surviving with Domain Reload disabled.

## Package skills

Each `com.emreemiroglu.*` package ships its own agent skill in `Skills~/` (Unity ignores `~`
folders). When the task is mostly about one package (abilities, skills, character controller,
pooling, persistence, signals, MVC base classes, tasks, patterns, helpers, debug logging,
utilities), read that package's skill — it is in the package cache:

```
core-game-template/Library/PackageCache/com.emreemiroglu.<package>@<hash>/Skills~/<skill>/SKILL.md
```

| Package | Skill folder |
|---|---|
| abilitysystem | `unity-ability-system` |
| designpatterns | `unity-design-patterns` |
| gamestudiokit | `unity-game-studio-kit` |
| helpers | `unity-helpers` |
| modelviewmediatorcontroller | `unity-model-view-mediator-controller` |
| persistentdata | `unity-persistent-data` |
| pool | `unity-pool` |
| prodebug | `unity-pro-debug` |
| signalbus | `unity-signal-bus` |
| skillsystem | `unity-skill-system` |
| taskmanagement | `unity-task-management` |
| topdowncharactercontroller | `unity-top-down-character-controller` |
| utilities | `unity-utilities` |

`scripts/sync-package-skills.sh` copies all of them into `.claude/skills/` so they load
automatically (run it from `core-game-template/` after Unity has resolved the packages). The
package skills describe the package in general; when they disagree with this skill about *how this
project wires things* (scopes, signal declaration, persistence pattern), this skill wins.

## Troubleshooting

| Symptom | Cause → fix |
|---|---|
| `InvalidOperationException: Signal 'X' has not been declared` | Not declared, declared in a child scope while used by a parent/sibling, or used in a constructor before the declaring scope built. Declare in the owning scope with `builder.DeclareSignal<X>()`. |
| Works on first Play, broken on second Play | Static state with Domain Reload disabled. Reset statics in a `SubsystemRegistration` method. |
| Handler/mediator never reacts | Registered with `Register<T>` instead of `RegisterEntryPoint<T>()`, mediator lacks `IInitializable, IDisposable`, or `Initialize` override without `base.Initialize()`. |
| Handler runs twice | Registered in two scopes, or a widget prefab (Currency/Settings) placed twice in one panel. |
| `VContainerException: No such registration of type X` | Registered in a child/sibling scope, view not in the scene of a `RegisterComponentInHierarchy` scope, or missing `[SerializeField]` assignment on a widget scope. |
| Panel never appears / several panels at once | Wrong `UIPanelVo` type or missing `CanvasGroup` in the prefab; activation controller not called from `ChangeUIPanelSignal`; enum value inserted instead of appended. |
| Save values reset every run | `LoadData()` throws (struct renamed/changed, file from an older format) → `SaveData()` with defaults. Keep persisted structs backward compatible. |
| `KeyNotFoundException` for a currency/sound/etc. | Enum-keyed dictionary in a settings asset or view lacks the new key; fill it in the inspector (and use `TryGetValue` at runtime). |
| Player build: `The type or namespace name 'UnityEditor' could not be found` | Editor API in `CoreGameTemplate.Runtime` without `#if UNITY_EDITOR`. |
| `CS0246` for a package namespace | `CoreGameTemplate.Runtime.asmdef` doesn't reference that package's runtime assembly. |
| `CS0234: 'Runtime' does not exist in the namespace 'X'` inside `Library/PackageCache/...` | Two packages ship assets with the same GUIDs, so a GUID reference resolves to the other package. Update the packages (AbilitySystem ≥ 1.2.1, SkillSystem/DesignPatterns/TopDownCharacterController ≥ 1.1.1 have unique GUIDs) and refresh `packages-lock.json`. |
| Play starts in the wrong scene | `StartupSceneLoader` disabled, or Build Settings scene 0 isn't Bootstrap. |
