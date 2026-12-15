# Templates

Starting points that match the template's code style. Copy, rename to `.cs`, replace the
placeholders, delete what the feature does not need.

| Placeholder | Meaning | Example |
|---|---|---|
| `{Area}` | Scene/lifetime area; folder and last namespace segment | `Game`, `MainMenu`, `CrossScene` |
| `{Feature}` | Feature name shared by settings/model | `Game`, `Score`, `Tutorial` |
| `{Panel}` | Panel name without `PanelView` | `Pause` |
| `{Action}` | Controller action | `ResumeButton`, `PausePanelActivation` |
| `{Model}` / `{Settings}` / `{View}` | Generic arguments shared by mediator and controllers | `GameModel` / `GameSettings` / `PausePanelView` |
| `{Signal}` | Signal type | `PlayGameSignal` |
| `{feature}`, `{panel}`, `{action}`, `{area}` | camelCase form, for fields and parameters | `score`, `pause`, `resumeButton`, `mainMenu` |

| File | Goes to | Registered with |
|---|---|---|
| `Signal.cs.txt` | `Signals/{Area}/{Area}Signals.cs` (append) | `builder.DeclareSignal<{Signal}>()` in the owner scope |
| `Settings.cs.txt` | `Data/ScriptableObjects/{Area}/{Feature}Settings.cs` | `RegisterInstance(settings).AsSelf()` (+ `[SerializeField]` on the scope) |
| `PersistentModel.cs.txt` | `Models/{Area}/{Feature}Model.cs` + `Data/ValueObjects/{Area}/{Feature}PersistentData.cs` | `Register<{Feature}Model>(Lifetime.Singleton).AsSelf()` |
| `PanelView.cs.txt` | `Views/{Area}/{Panel}PanelView.cs` | `RegisterComponentInHierarchy<{Panel}PanelView>().AsSelf()` |
| `PanelActivationController.cs.txt` | `Controllers/{Area}/{Panel}PanelActivationController.cs` | `RegisterEntryPoint<…>().AsSelf()` |
| `ButtonController.cs.txt` | `Controllers/{Area}/{Action}Controller.cs` | `RegisterEntryPoint<…>().AsSelf()` |
| `PanelMediator.cs.txt` | `Views/{Area}/{Panel}PanelMediator.cs` | `RegisterEntryPoint<…>().AsSelf()` |
| `Handler.cs.txt` | `Handlers/{Area}/{Feature}Handler.cs` | `RegisterEntryPoint<…>().AsSelf()` in `HandlerBindings` |
| `SceneScope.cs.txt` | `Scopes/{Area}/{Area}Scope.cs` | component on `---SceneScopes---`, Parent = `CrossSceneScope` |

Also add the new `UIPanelTypes` / enum values at the **end** of the enum.
