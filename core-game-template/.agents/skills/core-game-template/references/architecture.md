# CoreGameTemplate architecture

## Contents
1. [Repository and project layout](#1-repository-and-project-layout)
2. [Scopes](#2-scopes)
3. [Boot flow and scene flow](#3-boot-flow-and-scene-flow)
4. [Signal catalogue](#4-signal-catalogue)
5. [Features](#5-features)
6. [UI panel system](#6-ui-panel-system)
7. [Persistence](#7-persistence)
8. [Audio and settings](#8-audio-and-settings)
9. [Project-side helpers](#9-project-side-helpers)
10. [Editor tooling and project settings](#10-editor-tooling-and-project-settings)
11. [Packages](#11-packages)

## 1. Repository and project layout

```
CoreGameTemplate/                     repository root (README, CHANGELOG, LICENSE)
└─ core-game-template/                Unity project (Unity 6000.7)
   ├─ .claude/skills/                 agent skills (this skill, unity-cli)
   ├─ Packages/manifest.json          git UPM dependencies + PrimeTween tarball
   └─ Assets/
      ├─ Scripts/Runtime/             CoreGameTemplate.Runtime.asmdef
      │  ├─ Controllers/{Area}/       {Action}Controller : Controller<TModel, TSettings, TView>
      │  ├─ Data/ScriptableObjects/{Area}/   {X}Settings : ScriptableObject
      │  ├─ Data/ValueObjects/{Area}/        *PersistentData structs, UIPanelVo
      │  ├─ Enums/CrossScene/         SceneID, UIPanelTypes, CurrencyTypes, AudioTypes, MusicTypes, SoundTypes, SettingsTypes
      │  ├─ Handlers/{Area}/          {Area}Handler : SignalListener (flow orchestration)
      │  ├─ Interfaces/               ISignalListenable (= IInitializable + IDisposable)
      │  ├─ Models/{Area}/            {X}Model : Model<{X}Settings>
      │  ├─ Scopes/{Area}/            LifetimeScopes
      │  ├─ Signals/{Area}/           {Area}Signals.cs (readonly structs)
      │  ├─ Temp/                     SignalListener, MonoSignalListener base classes
      │  ├─ Utilities/Extensions/     DeclareSignal / RegisterSignalBus / RegisterPoolService / CanvasGroup helper
      │  └─ Views/{Area}/             {X}View : View and {X}Mediator : Mediator<...>
      ├─ Scripts/Editor/              CoreGameTemplate.Editor.asmdef (StartupSceneLoader)
      ├─ ScriptableObjects/{Area}/    settings assets, VContainerSettings, PoolConfig
      ├─ Prefabs/{Area}/              canvases, panels, widgets, ---ProjectScopes---
      ├─ Scenes/                      Bootstrap (0), MainMenu (1), Game (2)
      ├─ Resources/PersistentData/    PersistentDataConfig.asset
      ├─ Art/                         sprites, font, audio mixer and clips
      └─ Plugins/                     PrimeTween, SerializedCollections, TextMesh Pro
```

`{Area}` is one of `Application`, `Bootstrap`, `CrossScene`, `MainMenu`, `Game` and is also the
last namespace segment (`CoreGameTemplate.Runtime.Models.Game`). All enums live in
`Enums/CrossScene` because every scene uses them.

## 2. Scopes

| Scope | Where | Parent | Registers |
|---|---|---|---|
| `ApplicationScope` | `---ProjectScopes---` prefab (root scope in `VContainerSettings`) | — | `PersistentDataServiceUtilities.Initialize()`, `SignalBus` (`RegisterSignalBus`), `PoolService` (`RegisterPoolService(poolConfig)`), `ApplicationSettings`, `ApplicationModel`, signals `InitializeApplicationSignal`, `QuitApplicationSignal`, `ApplicationHandler`. `Start()` fires `InitializeApplicationSignal`. |
| `CrossSceneScope` | same prefab (`AudioView` is a child of it) | root | `CrossSceneSettings`, `Settings`, `CurrencySettings`, `LevelSettings`, their models, signals `LoadSceneSignal`, `PlayAudioSignal`, `ChangeCurrencySignal`, `RefreshCurrencyVisualSignal`, `ChangeUIPanelSignal`, `PlayAudioController`, `AdjustSettingsController`, `AudioView` + `AudioMediator`, `CurrencyHandler`, `SceneManagementHandler`. |
| `BootstrapScope` | `Bootstrap.unity` → `---SceneScopes---` | `CrossSceneScope` | `BootstrapSettings`, `BootstrapModel`, `InitializeBootstrapSignal`, logo controllers, `LogoHolderPanelView` + mediator, `BootstrapHandler`. `Start()` fires `InitializeBootstrapSignal`. |
| `MainMenuScope` | `MainMenu.unity` → `---SceneScopes---` | `CrossSceneScope` | `MainMenuSettings`, `MainMenuModel`, `InitializeMainMenuSignal`, start/shop panel controllers, views, mediators, `MainMenuHandler`. `Start()` fires `InitializeMainMenuSignal`. |
| `GameScope` | `Game.unity` → `---SceneScopes---` | `CrossSceneScope` | `GameSettings`, `TutorialSettings`, `GameModel`, `TutorialModel`, game signals, in-game / game-over / tutorial panels, `GameHandler`. `Start()` fires `InitializeGameSignal`. |
| `CurrencyScope` | `CurrencyView.prefab` (nested in panels) | `CrossSceneScope` | `CurrencyView` (serialized field), `CurrencyDisplayController`, `CurrencyButtonController`, `CurrencyMediator`. |
| `SettingsScope` | `SettingsView.prefab` (nested in panels) | `CrossSceneScope` | `SettingsView`, settings controllers, `SettingsMediator`. |

Notes:
- Scene scopes use `RegisterComponentInHierarchy<TView>()` — the view must exist exactly once in
  that scene. Widget scopes use `RegisterInstance(serializedView)` because several instances
  exist in one scene (each panel prefab nests its own Currency/Settings widget).
- `parentReference` is set in the inspector by type name
  (`CoreGameTemplate.Runtime.Scopes.CrossScene.CrossSceneScope`). A new scene scope must set it.
- Scope methods are ordered `ModelBindings → ControllerBindings → MediationBindings →
  HandlerBindings` (`GameScope` binds mediation before controllers; both work because
  declaring is immediate in child scopes — see §9).
- The `Start()` "Initialize…Signal" call is the scene's entry point: everything is built and all
  entry points are initialized when `Start` runs.

## 3. Boot flow and scene flow

```
Play / app start
 └─ VContainer builds ApplicationScope + CrossSceneScope (---ProjectScopes---, DontDestroyOnLoad)
     ├─ ApplicationScope.Start → InitializeApplicationSignal → ApplicationHandler: targetFrameRate, runInBackground, never sleep
     └─ AudioView.Start → AudioMediator → AdjustSettingsController: apply saved music/sound volume to the mixer
Bootstrap.unity (index 0)
 └─ BootstrapScope.Start → InitializeBootstrapSignal → BootstrapHandler
     ├─ LogoHolderPanelMediator.Initialize: set logo sprite, show panel, PrimeTween scale tween
     └─ after BootstrapSettings.SceneActivationDuration (UniTask.Delay) → LoadSceneSignal(MainMenu)
MainMenu.unity (index 1)
 └─ InitializeMainMenuSignal → MainMenuHandler → ChangeUIPanelSignal(StartPanel) + PlayAudioSignal(Music, BackgroundMusic)
     ├─ Play button → PlayAudioSignal(UIClick) + LoadSceneSignal(Game)
     └─ Currency button (widget) → ChangeUIPanelSignal(ShopPanel); Home → ChangeUIPanelSignal(StartPanel)
Game.unity (index 2)
 └─ InitializeGameSignal → GameHandler
     ├─ tutorial not shown → ChangeUIPanelSignal(TutorialPanel) → close button → TutorialModel.SetIsTutorialShowed(true) + PlayGameSignal
     └─ PlayGameSignal → ChangeUIPanelSignal(InGamePanel) (level text = LevelModel index + 1)
         Win/Fail buttons → GameOverSignal(isSuccess) → GameHandler:
             PlayAudioSignal(GameWin/GameFail), ChangeUIPanelSignal(GameOverPanel),
             SetupGameOverPanelSignal(isSuccess), LevelModel.ChangeLevelIndex(+1 on win)
         Next/Restart → PlayGameSignal; Main menu / settings exit → GameExitSignal → LoadSceneSignal(MainMenu)
Settings widget exit button: MainMenu → QuitApplicationSignal (Application.Quit / exit play mode), Game → GameExitSignal
```

`SceneManagementHandler` loads scenes by build index (`SceneManager.LoadScene((int)sceneID)`).

## 4. Signal catalogue

| Signal | Payload | Declared in | Fired by | Handled by |
|---|---|---|---|---|
| `InitializeApplicationSignal` | — | ApplicationScope | `ApplicationScope.Start` | `ApplicationHandler` |
| `QuitApplicationSignal` | — | ApplicationScope | `ExitButtonController` (MainMenu) | `ApplicationHandler` |
| `LoadSceneSignal` | `SceneID` | CrossSceneScope | Bootstrap/Game handlers, `PlayButtonController` | `SceneManagementHandler` |
| `PlayAudioSignal` | `AudioTypes`, `MusicTypes`, `SoundTypes` | CrossSceneScope | most button controllers, handlers | `AudioMediator` → `PlayAudioController` |
| `ChangeCurrencySignal` | `CurrencyTypes`, `int Amount`, `bool IsSet` | CrossSceneScope | `AddCurrencyButtonController` | `CurrencyHandler` |
| `RefreshCurrencyVisualSignal` | `CurrencyTypes` | CrossSceneScope | `CurrencyHandler` | every `CurrencyMediator` |
| `ChangeUIPanelSignal` | `UIPanelTypes` | CrossSceneScope | handlers, navigation buttons | every panel mediator, `SettingsMediator` (closes its menu) |
| `InitializeBootstrapSignal` | — | BootstrapScope | `BootstrapScope.Start` | `BootstrapHandler` |
| `InitializeMainMenuSignal` | — | MainMenuScope | `MainMenuScope.Start` | `MainMenuHandler` |
| `InitializeGameSignal` | — | GameScope | `GameScope.Start` | `GameHandler` |
| `PlayGameSignal` | — | GameScope | `GameHandler`, tutorial close, replay buttons | `GameHandler` |
| `GameOverSignal` | `bool IsSuccess` | GameScope | win/fail buttons | `GameHandler` |
| `GameExitSignal` | — | GameScope | return-to-menu, settings exit in Game | `GameHandler` |
| `SetupGameOverPanelSignal` | `bool IsSuccess` | GameScope | `GameHandler` | `GameOverPanelMediator` |

`PlayAudioSignal` always carries all three enums; only the one matching `AudioType` is used
(`MusicTypes.BackgroundMusic` is passed as a dummy for sounds).

## 5. Features

| Feature | Settings | Model | View(s) | Mediator | Controllers |
|---|---|---|---|---|---|
| Application | `ApplicationSettings` (max frame rate, run in background) | `ApplicationModel` | — | — | — (`ApplicationHandler`) |
| Logo | `BootstrapSettings` (logo sprite, delay, `TweenSettings<float>`) | `BootstrapModel` | `LogoHolderPanelView` | `LogoHolderPanelMediator` | `LogoImage`, `LogoPanelActivation`, `LogoTween` |
| Audio | `Settings` (mixer, music/sound clip dictionaries) | `SettingsModel` | `AudioView` (`AudioTypes → AudioSource`) | `AudioMediator` | `PlayAudio`, `AdjustSettings` |
| Settings widget | `Settings` | `SettingsModel` | `SettingsView` | `SettingsMediator` | `SettingsVerticalGroup`, `SettingsButtonVisual`, `SettingsButton`, `MainButton`, `ExitButton` |
| Currency widget | `CurrencySettings` (default values per `CurrencyTypes`) | `CurrencyModel` | `CurrencyView` (texts and buttons per type) | `CurrencyMediator` | `CurrencyDisplay`, `CurrencyButton` |
| Level | `LevelSettings` (empty) | `LevelModel` (current index) | — | — | used by start/in-game panel activation, `GameHandler` |
| Main menu | `MainMenuSettings` (empty) | `MainMenuModel` | `StartPanelView`, `ShopPanelView` | `StartPanelMediator`, `ShopPanelMediator` | `StartPanelActivation`, `PlayButton`, `ShopPanelActivation`, `HomeButton` |
| Game | `GameSettings` (empty) | `GameModel` | `InGamePanelView`, `GameOverPanelView` | `InGamePanelMediator`, `GameOverPanelMediator` | `InGamePanelActivation`, `WinButton`, `FailButton`, `AddCurrencyButton`, `GameOverPanelActivation`, `SetupGameOverPanel`, `ReplayButtons`, `ReturnToMainMenuButton` |
| Tutorial | `TutorialSettings` (empty) | `TutorialModel` (shown flag) | `TutorialPanelView` | `TutorialPanelMediator` | `TutorialPanelActivation`, `TutorialCloseButton` |

Empty settings assets exist on purpose: they are the place for the feature's tunables. A
controller may take a second model from a parent scope through its constructor (e.g.
`InGamePanelActivationController` takes `LevelModel`).

## 6. UI panel system

- `UIPanelVo` (`Data/ValueObjects/CrossScene/UIPanel_VO.cs`, serializable struct): `UIPanelType` +
  `CanvasGroup`.
- `CanvasGroup.ChangeUIPanelCanvasGroupActivation(bool)` (`UIExtensions`): alpha 1/0,
  `interactable`, `blocksRaycasts`. The GameObject stays active, so the mediator keeps receiving
  `ChangeUIPanelSignal`.
- Each panel's activation controller shows itself when the signal's type equals its own and hides
  otherwise — so firing `ChangeUIPanelSignal(X)` is the whole navigation API. Only panels of the
  current scene react; a type with no panel in the scene hides all of them.
- Panels are prefabs in `Prefabs/{Area}`; scenes reference them under `---UI---` (via the
  `{Area}Canvas` prefab). Panels nest the `CurrencyView` and `SettingsView` widget prefabs.
- Initial state: every panel prefab should start hidden (alpha 0, not interactable); the scene's
  handler fires the first `ChangeUIPanelSignal` from its `Initialize…Signal`.

## 7. Persistence

- `PersistentDataServiceUtilities` (PersistentData package) is initialised once in
  `ApplicationScope.ServiceBindings` from `Resources/PersistentData/PersistentDataConfig.asset`
  (serializer type, file extension, AES key/IV for encrypted JSON).
- Models save structs under `nameof(_field)` → `Application.persistentDataPath/_field.<ext>`:
  `_currencyPersistentData`, `_levelPersistentData`, `_settingsPersistentData`,
  `_tutorialPersistentData`.
- `Load` throws when the file does not exist → the constructor's `catch` saves the defaults.
- The structs are serialized with Newtonsoft JSON: public fields (or a constructor whose parameter
  names match) are required. Adding a field is safe (missing → default); renaming/removing loses
  that value.
- To wipe saves while testing: delete the files in `Application.persistentDataPath` (or call
  `PersistentDataServiceUtilities.DeleteAll()` from a temporary editor menu).

## 8. Audio and settings

- `AudioView` holds one `AudioSource` per `AudioTypes` (Music, Sound). Music: `clip` + `loop` +
  `Play()`; sound: `PlayOneShot`.
- `SettingsModel.SetMusic/SetSound` set the exposed mixer parameters `MUSIC_PARAM` (−20 dB on,
  −80 dB muted) and `SOUND_PARAM` (−10 dB on, −80 dB muted) on `Art/Audio/AudioMixer.mixer`.
  New exposed parameters must be created in the mixer asset.
- Haptic is only a persisted flag (`IsHapticMuted`); there is no vibration code yet — read the
  flag before triggering haptics.
- New clips: add the enum value (append), then the entry in `Settings.Musics`/`Settings.Sounds`.

## 9. Project-side helpers

- `SignalBusContainerBuilderExtension`
  - `RegisterSignalBus()` — singleton `SignalBus.Runtime.SignalBus`; caches it in a static field in a
    build callback. Only in `ApplicationScope`.
  - `DeclareSignal<T>()` — if the bus is cached (all child scopes), declares immediately during
    `Configure`; otherwise (root scope) declares in a build callback. Skips already-declared
    signals. The cache is reset in `SubsystemRegistration` and by `RegisterSignalBus`, because
    Domain Reload is disabled.
- `PoolServiceContainerBuilderExtension.RegisterPoolService(poolConfig)` — `PoolService` singleton
  with `PoolConfig` (`ScriptableObjects/Application/PoolConfig.asset`). Resolve `PoolService` and
  call its `Initialize()` before `GetMono<T>()`/`GetPure<T>()` (see the Pool package skill).
- `SignalListener` (plain class, `protected readonly SignalBus.Runtime.SignalBus SignalBus`) and
  `MonoSignalListener` (MonoBehaviour, `PostConstruct(signalBus)` for `[Inject]` method injection)
  — base classes for handlers: implement `SetSubscriptions(bool)`; `Initialize`/`Dispose` call it.

## 10. Editor tooling and project settings

- `StartupSceneLoader` (`[InitializeOnLoad]`): on Play, saves the open scene path, opens Build
  Settings scene 0 and plays from there; on exit, reopens the previous scene. Toggle with
  *Tools → CoreGameTemplate → StartupSceneLoader → (Don't) Load Startup Scene On Play*
  (EditorPrefs key `LoadStartupScene`).
- Enter Play Mode Options are enabled with domain and scene reload disabled
  (`ProjectSettings/EditorSettings.asset`).
- `VContainerSettings` (`Assets/ScriptableObjects/VContainerSettings.asset`, in Preloaded Assets):
  `RootLifetimeScope` = `---ProjectScopes---`, diagnostics enabled (*Window → VContainer
  Diagnostics*).
- Build Settings: Bootstrap (0), MainMenu (1), Game (2) — must match `SceneID`.

## 11. Packages

| Package | Used by the template code | Notes |
|---|---|---|
| VContainer (`jp.hadashikick.vcontainer`) | yes | DI, scopes, entry points |
| SignalBus | yes | one bus, registered in `ApplicationScope` |
| ModelViewMediatorController | yes | base classes of every feature |
| PersistentData | yes | saves |
| Pool | yes (registered) | `PoolService` available to every scope |
| Utilities | yes | `TextFormatter.FormatNumber` in `CurrencyDisplayController` |
| UniTask, PrimeTween, SerializedDictionary, TextMesh Pro (ugui) | yes | async delay, tweens, inspector dictionaries, texts |
| AbilitySystem, SkillSystem, TopDownCharacterController, TaskManagement, DesignPatterns, Helpers, ProDebug | installed, not referenced yet | add the runtime assembly to `CoreGameTemplate.Runtime.asmdef` before using them; read their package skills |
