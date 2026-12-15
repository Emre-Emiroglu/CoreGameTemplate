# Stack profile: core-game-template

The Head of Studio's default stack: a Unity 6 mobile project built on
[CoreGameTemplate](https://github.com/Emre-Emiroglu/CoreGameTemplate) or the same set of
`com.emreemiroglu.*` packages. Engineering agents follow this profile for every TDD, task and review.

**The project's own skill wins.** If the project has a `core-game-template` skill (or a renamed copy of
it), read it before changing code — it holds the exact scope tree, signal catalogue, recipes and
templates of *this* project. This profile is the summary the studio plans with; the skill is the
reference you code against. Package-level details are in each package's skill (`Skills~/`, synced into
`.claude/skills/` by the installer's "Sync Package Skills").

## Building blocks

| Concern | Mechanism |
|---|---|
| Dependency injection | VContainer `LifetimeScope`s, one per lifetime: application → cross-scene → scene → widget |
| Messaging | One application-wide `SignalBus.Runtime.SignalBus`; signals are `readonly struct`s |
| Feature code | ModelViewMediatorController: `{X}Settings` (ScriptableObject) → `{X}Model` → `{X}View` → `{X}Mediator` → `{Action}Controller` |
| Cross-feature flow | `*Handler` classes (`SignalListener` entry points) reacting to signals |
| Persistence | PersistentData: `*PersistentData` structs saved/loaded inside the model |
| Pooling | Pool package for anything spawned repeatedly |
| UI panels | View + `UIPanelVo` (panel type + `CanvasGroup`), switched by a change-panel signal |
| Async / tweens | UniTask (`UniTaskVoid` + `.Forget()`, cancellation), PrimeTween (`TweenSettings<T>` in settings assets) |
| Inspector dictionaries | `SerializedDictionary<TKey, TValue>` |

## Rules for designs, TDDs and code

1. **Narrowest scope that owns the feature.** App-lifetime services → application/cross-scene scope;
   one scene → that scene's scope; a reusable widget in several panels → its own small scope on the
   prefab. Children resolve from parents, never the reverse.
2. **Signals are declared once, in the owning scope, before use** (`DeclareSignal<T>()`), as
   `public readonly struct {Name}Signal` with get-only properties. A signal fired in a scene scope and
   consumed higher up is declared higher up. Never create a second bus; write the type as
   `SignalBus.Runtime.SignalBus`.
3. **Every subscription has its unsubscription** with the same method (`SetSubscriptions(bool)`); no
   lambdas for listeners; never `RemoveAllListeners()`.
4. **Lifecycle through VContainer entry points.** Mediators (`IInitializable, IDisposable`), handlers
   and controllers are registered with `RegisterEntryPoint<T>().AsSelf()`; views via
   `RegisterComponentInHierarchy` or `RegisterInstance`; settings with `RegisterInstance`; models as
   singletons. Wiring order in a scope: models → controllers (declare signals here) → mediators → handlers.
5. **Layers stay in their lanes.** View: serialized references and getters, no logic. Mediator:
   subscriptions, routes events to controllers. Controller: one action. Model: state + load/save, no
   scene objects. Handler: cross-feature flow. Features talk to each other only through signals.
6. **Persisted models**: defaults → `try { LoadData(); } catch { SaveData(); }` in the constructor, save
   after every change, field names and persisted struct members never renamed (saves break); enum-keyed
   collections get missing keys added after loading.
7. **Panels** are shown/hidden through their `CanvasGroup`, never `SetActive` (mediators must keep
   receiving signals). New panel types are appended to the enum.
8. **Enums used as serialized keys or scene indices are append-only.**
9. **Domain Reload is disabled**: statics survive Play sessions — reset them in a
   `[RuntimeInitializeOnLoadMethod(RuntimeInitializeLoadType.SubsystemRegistration)]` method.
10. **Editor code** stays in the editor assembly or behind `#if UNITY_EDITOR`.
11. **Assemblies**: a new package dependency needs a reference in the runtime asmdef; packages in
    `Library/PackageCache` are read-only.
12. **Code style**: `sealed` classes; `#region` blocks (Fields, ReadonlyFields, Getters, Properties,
    Constructor, Core, Executes, SignalReceivers, ButtonReceivers, ViewReceivers, Bindings, Cycle);
    `[SerializeField] private` fields with read-only getters; `_camelCase` private fields; XML `<summary>`
    on public types and members; one type per file; folder = namespace;
    `[CreateAssetMenu(menuName = "<Project>/{Area}/{Name}")]` for settings assets.

## Packages the studio can plan with

AbilitySystem, SkillSystem, TopDownCharacterController, TaskManagement, DesignPatterns, Helpers,
ProDebug, Pool, PersistentData, SignalBus, ModelViewMediatorController, Utilities. Prefer an existing
package over new code; read its skill before designing around it.

## TDD mapping

For each GDD system the TDD names: owning scope, settings asset, model (+ persisted struct), views,
mediators, controllers, handlers, signals (owner scope, payload), pooled objects, and the editor steps
(assets, prefabs, scene objects, dictionaries to fill).

## Verification

Compile, and run the EditMode tests the project has (per the profile's `testing` mode), with the Unity CLI when it is installed (`unity-cli` skill:
`unity status`, `unity recompile`, `unity test`). Play from the bootstrap scene, twice in a row, to catch
static state surviving with Domain Reload disabled. If no Unity CLI or Editor is reachable, say the
change is **not verified** and list what the Head of Studio should check in the Editor.
