# CoreGameTemplate recipes

Each recipe lists the files to add or change (in order), the code, and the editor steps to hand
over to the user. Placeholders: `{Area}` (`Game`, `MainMenu`, `CrossScene`, …), `{Feature}`,
`{Action}`. Templates referenced here are in `../templates/`.

## Contents
1. [Add a signal](#1-add-a-signal)
2. [Add a UI panel (popup, screen)](#2-add-a-ui-panel)
3. [Add a button to an existing panel](#3-add-a-button-to-an-existing-panel)
4. [Add a persisted model](#4-add-a-persisted-model)
5. [Add a currency type](#5-add-a-currency-type)
6. [Add a sound effect or music track](#6-add-a-sound-effect-or-music-track)
7. [React to win / lose / level start](#7-react-to-win--lose--level-start)
8. [Add a cross-scene service](#8-add-a-cross-scene-service)
9. [Add a scene](#9-add-a-scene)
10. [Add a reusable widget with its own scope](#10-add-a-reusable-widget-with-its-own-scope)
11. [Use another package (AbilitySystem, SkillSystem, TopDownCharacterController, Pool, …)](#11-use-another-package)
12. [Gameplay objects in the scene (MonoBehaviours)](#12-gameplay-objects-in-the-scene)
13. [Add a tween or a delay](#13-add-a-tween-or-a-delay)
14. [Rename the project / start a new game from the template](#14-start-a-new-game-from-the-template)

---

## 1. Add a signal

1. Pick the owner: the narrowest scope whose lifetime covers **every** sender and receiver.
   Anything that crosses scenes or is handled by a cross-scene object → `CrossSceneScope`.
2. Add the struct to `Signals/{Area}/{Area}Signals.cs`:

```csharp
public readonly struct LevelStartedSignal
{
    #region Properities
    public int LevelIndex { get; }
    #endregion

    #region Constructor
    public LevelStartedSignal(int levelIndex) => LevelIndex = levelIndex;
    #endregion
}
```

3. Declare it in the owner scope's `ControllerBindings`:
   `builder.DeclareSignal<LevelStartedSignal>();`
4. Fire: `_signalBus.Fire(new LevelStartedSignal(index));` — subscribe in a mediator or handler
   (`SetSubscriptions(bool)`, method receiver `OnLevelStartedSignal(LevelStartedSignal signal)`).

## 2. Add a UI panel

Example: a `PausePanel` in the Game scene with Resume and Main Menu buttons.

1. `Enums/CrossScene/UIPanelTypes.cs` — **append** `PausePanel`.
2. `Views/Game/PausePanelView.cs` from `templates/PanelView.cs.txt` (fields: `UIPanelVo`,
   `resumeButton`, `mainMenuButton`).
3. `Controllers/Game/PausePanelActivationController.cs` from
   `templates/PanelActivationController.cs.txt` (model/settings: `GameModel`, `GameSettings`).
4. One controller per button from `templates/ButtonController.cs.txt`:
   - `ResumeButtonController` → `_signalBus.Fire(new ChangeUIPanelSignal(UIPanelTypes.InGamePanel));`
     + click sound.
   - Main menu → reuse the existing flow: `_signalBus.Fire(new GameExitSignal());`.
5. `Views/Game/PausePanelMediator.cs` from `templates/PanelMediator.cs.txt`: subscribe
   `ChangeUIPanelSignal` → activation controller; buttons → controllers.
6. Opening it: a pause button on `InGamePanelView` + `PauseButtonController` firing
   `ChangeUIPanelSignal(UIPanelTypes.PausePanel)` (recipe 3).
7. `GameScope`:

```csharp
// ControllerBindings
builder.RegisterEntryPoint<PausePanelActivationController>().AsSelf();
builder.RegisterEntryPoint<ResumeButtonController>().AsSelf();
// MediationBindings
builder.RegisterComponentInHierarchy<PausePanelView>().AsSelf();
builder.RegisterEntryPoint<PausePanelMediator>().AsSelf();
```

8. Pausing gameplay itself (time scale, input) belongs in a controller or the `GameHandler`, not
   in the view.

Editor steps for the user: duplicate a panel prefab in `Prefabs/Game` (or create one under the
Game canvas) with a `CanvasGroup` starting at alpha 0 / not interactable / no raycasts; add
`PausePanelView`, set `UIPanelVo` = `PausePanel` + its `CanvasGroup`, assign the buttons; put it
under the Game canvas in `Game.unity` (exactly one instance, because the scope uses
`RegisterComponentInHierarchy`).

## 3. Add a button to an existing panel

1. View: `[SerializeField] private Button xButton;` + `public Button XButton => xButton;`.
2. Controller: `templates/ButtonController.cs.txt` with the panel's model/settings/view types.
3. Mediator: inject the controller, `View.XButton.onClick.AddListener(OnXButtonClicked)` in the
   `true` branch, `RemoveListener` with the same method in the `false` branch,
   `private void OnXButtonClicked() => _xButtonController.Execute();` in `#region ButtonReceivers`.
4. Scope: `builder.RegisterEntryPoint<XButtonController>().AsSelf();` next to the panel's other
   controllers.
5. Editor: add the button to the prefab and assign it.

## 4. Add a persisted model

Example: best score in `CrossScene`.

1. `Data/ValueObjects/CrossScene/ScorePersistentData.cs`:

```csharp
namespace CoreGameTemplate.Runtime.Data.ValueObjects.CrossScene
{
    public struct ScorePersistentData
    {
        #region Fields
        public int BestScore;
        #endregion

        #region Constructor
        public ScorePersistentData(int bestScore) => BestScore = bestScore;
        #endregion
    }
}
```

2. `Data/ScriptableObjects/CrossScene/ScoreSettings.cs` (`templates/Settings.cs.txt`).
3. `Models/CrossScene/ScoreModel.cs` (`templates/PersistentModel.cs.txt`):
   `TrySetBestScore(int score)` updates and saves.
4. `CrossSceneScope`: `[SerializeField] private ScoreSettings scoreSettings;`,
   `builder.RegisterInstance(scoreSettings).AsSelf();`,
   `builder.Register<ScoreModel>(Lifetime.Singleton).AsSelf();`.
5. Editor: create the asset (*Create → CoreGameTemplate → CrossScene → ScoreSettings*) in
   `ScriptableObjects/CrossScene`, assign it on `CrossSceneScope` in the `---ProjectScopes---`
   prefab.

Models that only live in one scene (e.g. per-run state) are registered in that scene's scope and
usually don't persist.

## 5. Add a currency type

1. Append to `Enums/CrossScene/CurrencyTypes.cs` (e.g. `Gem`).
2. `CurrencySettings.asset` → `DefaultCurrencyValues`: add `Gem` with its start value. Existing
   saves get it automatically (`CurrencyModel.AddMissingCurrencies`).
3. `CurrencyView.prefab`: add a text and a button and add them to `currencyTexts` /
   `currencyButtons` under the `Gem` key. `CurrencyDisplayController` skips types without a text.
4. Change it: `_signalBus.Fire(new ChangeCurrencySignal(CurrencyTypes.Gem, amount, isSet: false));`
   (negative `amount` to spend). For spending with a balance check, add a method to `CurrencyModel`
   (`bool TrySpend(CurrencyTypes type, int amount)`) and fire `RefreshCurrencyVisualSignal` after it
   — keep `CurrencyHandler` as the only place that fires the refresh after `ChangeCurrencySignal`.

## 6. Add a sound effect or music track

1. Append to `SoundTypes` (or `MusicTypes`).
2. Import the clip into `Art/Audio/SoundClips`; add it to `ScriptableObjects/CrossScene/Settings.asset`
   → `Sounds` (or `Musics`) under the new key.
3. Play it: `_signalBus.Fire(new PlayAudioSignal(AudioTypes.Sound, MusicTypes.BackgroundMusic, SoundTypes.Coin));`
   or for music `new PlayAudioSignal(AudioTypes.Music, MusicTypes.BossTheme, SoundTypes.UIClick)`
   (the unused enum is ignored).

## 7. React to win / lose / level start

`GameHandler` owns the game loop. To add behaviour:
- At level start: in `GameHandler.PlayGame()` (or subscribe to `PlayGameSignal` in your own
  handler/mediator). Load level content from `LevelModel.LevelPersistentData.CurrentLevelIndex`.
- On game over: subscribe to `GameOverSignal` (`IsSuccess`) in a new handler or mediator; don't
  add unrelated logic to `GameHandler.GameOver` beyond flow.
- Rewards: fire `ChangeCurrencySignal` from your handler on success.
- Level data: give `LevelSettings` a `LevelData[]`/prefab list and read it by index (wrap with
  `%` or clamp — the index keeps increasing after the last level).

New handler: `templates/Handler.cs.txt`, register with `builder.RegisterEntryPoint<XHandler>().AsSelf();`
in `GameScope.HandlerBindings`.

## 8. Add a cross-scene service

Example: a haptics service that respects the haptic setting.

1. Plain class in `Handlers/CrossScene` (or a controller if it has a view). Inject `SettingsModel`
   and check `SettingsModel.SettingsPersistentData.IsHapticMuted` before vibrating.
2. Trigger it with a signal declared in `CrossSceneScope` (`PlayHapticSignal`), subscribed in the
   handler — same shape as `PlayAudioSignal`.
3. Register in `CrossSceneScope.HandlerBindings` with `RegisterEntryPoint<T>().AsSelf()`.

Application-wide infrastructure (analytics, ads, remote config SDK wrappers) goes into
`ApplicationScope.ServiceBindings` instead.

## 9. Add a scene

1. Create `Assets/Scenes/{Name}.unity` with the same root layout as the others:
   `---World---`, `---UI---` (canvas prefab + EventSystem), `---SceneScopes---`, `---Others---`.
2. Append `{Name}` to `SceneID` and add the scene to Build Settings at that index.
3. `Data/ScriptableObjects/{Name}/{Name}Settings.cs`, `Models/{Name}/{Name}Model.cs`,
   `Signals/{Name}/{Name}Signals.cs` with `Initialize{Name}Signal`,
   `Handlers/{Name}/{Name}Handler.cs`, `Scopes/{Name}/{Name}Scope.cs` (`templates/SceneScope.cs.txt`).
4. Editor: `---SceneScopes---` gets the `{Name}Scope` component with **Parent = CrossSceneScope**
   and the settings asset assigned.
5. Navigate with `LoadSceneSignal(SceneID.{Name})`.

## 10. Add a reusable widget with its own scope

When the same widget appears in several panels of one scene (like `CurrencyView`/`SettingsView`),
`RegisterComponentInHierarchy` can't work (it expects one instance). Give the widget prefab its
own scope:

```csharp
public sealed class LivesScope : LifetimeScope
{
    #region Fields
    [Header("Lives Scope Fields")]
    [SerializeField] private LivesView livesView;
    #endregion

    #region Bindings
    protected override void Configure(IContainerBuilder builder)
    {
        builder.RegisterEntryPoint<LivesDisplayController>().AsSelf();

        builder.RegisterInstance(livesView).AsSelf();
        builder.RegisterEntryPoint<LivesMediator>().AsSelf();
    }
    #endregion
}
```

Editor: the scope component sits on the widget prefab root, `livesView` assigned, Parent =
`CrossSceneScope`. Each instance gets its own mediator/controllers; shared state lives in a model
registered in `CrossSceneScope`. Signals the widget uses must be declared in `CrossSceneScope`.

## 11. Use another package

1. Read the package's skill (`Library/PackageCache/com.emreemiroglu.<pkg>@*/Skills~/<skill>/SKILL.md`)
   for its own rules (naming, `Resources` paths, generators, build stripping).
2. Add the package's runtime assembly to `Assets/Scripts/Runtime/CoreGameTemplate.Runtime.asmdef`
   → `references` (`"AbilitySystem.Runtime"`, `"SkillSystem.Runtime"`,
   `"TopDownCharacterController.Runtime"`, `"TaskManagement.Runtime"`, `"DesignPatterns.Runtime"`,
   `"Helpers.Runtime"`, `"ProDebug.Runtime"` — check the exact asmdef name in the package; GUID or
   name both work).
3. Wrap the package's manager/service in the template's style:
   - global, long-lived → register in `ApplicationScope`/`CrossSceneScope`
     (`builder.Register<AbilityService>(Lifetime.Singleton).AsSelf()` around the package's manager,
     or `RegisterEntryPoint` when it needs `Initialize`/`Tick`);
   - gameplay-only → `GameScope`;
   - talk to the rest of the game through signals, persist through a model (recipe 4).
4. Examples:
   - **AbilitySystem/SkillSystem**: create ability/skill data with the package's editor generator,
     a `GameScope` entry point that initialises the manager and exposes `Execute`/`Unlock` to
     controllers; fire `PlayAudioSignal`/`ChangeCurrencySignal` from the controllers, persist
     unlocked skills in a model.
   - **TopDownCharacterController**: place its prefab in `Game.unity` under `---World---`; enable
     its input only after `PlayGameSignal` and disable on `GameOverSignal` (a `GameScope` handler).
   - **Pool**: `PoolService` is already registered; inject it, call `Initialize()` once (e.g. in a
     `GameScope` entry point) and `GetMono<T>()`/`ReleaseMono(obj)`; configure prefabs in
     `ScriptableObjects/Application/PoolConfig.asset`.

## 12. Gameplay objects in the scene

Scene MonoBehaviours that need injection:
- Put them under a scope's hierarchy and add them to the scope's **Auto Inject Game Objects**
  list, or register them with `builder.RegisterComponentInHierarchy<T>()`.
- Use `[Inject]` method injection; derive from `MonoSignalListener` if they listen to signals:

```csharp
public sealed class Obstacle : MonoSignalListener
{
    [Inject] protected override void PostConstruct(SignalBus.Runtime.SignalBus signalBus) => base.PostConstruct(signalBus);

    private void OnEnable() => Initialize();
    private void OnDisable() => Dispose();

    protected override void SetSubscriptions(bool isSubscribed)
    {
        if (isSubscribed) SignalBus.Subscribe<GameOverSignal>(OnGameOverSignal);
        else SignalBus.Unsubscribe<GameOverSignal>(OnGameOverSignal);
    }

    private void OnGameOverSignal(GameOverSignal signal) => enabled = false;
}
```

  (`[Inject]` needs `using VContainer;`.) Objects spawned at runtime: instantiate through
  `IObjectResolver.Instantiate(prefab)` or the pool, never plain `Instantiate` if they need
  injection.

## 13. Add a tween or a delay

- Tweens: put `TweenSettings<T>` (PrimeTween) in the feature's settings asset and call
  `Tween.Scale(transform, settings)` etc. in a controller (`LogoTweenController`). Stop tweens on
  objects that outlive the feature (`Tween.StopAll(target)` in `Dispose`).
- Delays/async: `private async UniTaskVoid DoX()` + `DoX().Forget()`; use
  `UniTask.Delay(ms, cancellationToken: token)` with a `CancellationTokenSource` cancelled in
  `Dispose` when the owner can be destroyed before the delay ends.

## 14. Start a new game from the template

- Keep the `CoreGameTemplate.*` namespaces unless the user asks to rename. A rename must change
  namespaces, both asmdef names/`rootNamespace`, the `parentReference` type names stored in scenes
  and prefabs (`CoreGameTemplate.Runtime.Scopes.CrossScene.CrossSceneScope`), `CreateAssetMenu`
  paths and the `StartupSceneLoader` menu path — do it in one pass and tell the user to reopen
  Unity.
- Replace `GameLogo.png`, `GameFont.asset`, audio clips and the sample buttons
  (`AddCurrencyButton`, win/fail buttons are debug UI for the sample loop).
- Set `ApplicationSettings` (frame rate), `BootstrapSettings` (logo, delay) and Player Settings
  (company, product, bundle id).
