# CoreGameTemplate

## 📝 Overview
CoreGameTemplate provides a robust foundation for mobile game projects, offering streamlined development, modular architecture, and reliable scalability through integrated package support. This template is designed with industry best practices, focusing on clean code architecture, performance optimization, and developer experience.

## 🚀 Getting Started

### 🛠️ Prerequisites
* Unity Editor 6000.7.0f1 or a compatible version.
* Basic understanding of C# and Unity development.

### 📦 Installation
1. Clone the repository.
```bash
  git clone https://github.com/Emre-Emiroglu/CoreGameTemplate.git
```
2. Open the `core-game-template` folder in Unity (Unity Hub → *Add project from disk*). The Package Manager resolves the git dependencies on first open.
3. Press Play in any scene: `StartupSceneLoader` starts from `Bootstrap` (build index 0) → `MainMenu` → `Game`.
4. Explore the example scenes to understand the architecture.

### 🗂️ Project Structure
The Unity project lives in `core-game-template/`:
* `Assets/Scripts/Runtime` (`CoreGameTemplate.Runtime`): all runtime code, split into `Scopes`, `Signals`, `Handlers`, `Models`, `Views` (views + mediators), `Controllers`, `Data` (settings ScriptableObjects and persistent value objects), `Enums` and `Utilities`, each with `Application` / `Bootstrap` / `CrossScene` / `MainMenu` / `Game` sub-folders.
* `Assets/Scripts/Editor` (`CoreGameTemplate.Editor`): editor tools (`StartupSceneLoader`).
* `Assets/Scenes`: `Bootstrap` (0), `MainMenu` (1), `Game` (2) — the order must match the `SceneID` enum.
* `Assets/ScriptableObjects`: settings assets, `VContainerSettings` (root scope) and `PoolConfig`.
* `Assets/Prefabs`: canvases, panels, the `CurrencyView` / `SettingsView` widgets and the `---ProjectScopes---` root scope prefab.
* `.claude/skills` (mirrored in `.agents/skills`): AI agent skills (see [Using with AI assistants](#-using-with-ai-assistants-claude-skill)).

At the repository root, the [GameStudioKit](https://github.com/Emre-Emiroglu/GameStudioKit) studio is installed:
`.claude/` (agents, workflow skills, rules, hooks, templates), `.agents/skills` (mirror), `Studio/` (the studio's
documents) and a block in `CLAUDE.md` / `AGENTS.md` (see [AI game studio](#-ai-game-studio-gamestudiokit)).

### 🧭 Scope Hierarchy
```
ApplicationScope   (---ProjectScopes--- prefab, root scope, lives for the whole app)
└─ CrossSceneScope (same prefab: audio, settings, currency, level, scene loading)
   ├─ BootstrapScope / MainMenuScope / GameScope  (one per scene, ---SceneScopes--- object)
   └─ CurrencyScope / SettingsScope               (widget prefabs nested in the panels)
```

## ✨ Key Features

### 🏗️ Architecture & Design Patterns
* **Model-View-Controller (MVC) Architecture**: Clean separation of data (Models), presentation (Views), orchestration (Mediators) and business logic (Controllers) using [ModelViewMediatorController](https://github.com/Emre-Emiroglu/ModelViewMediatorController).
* **Dependency Injection with VContainer**: Components are wired together using [VContainer](https://github.com/hadashiA/VContainer), providing better testability and reducing tight coupling.
* **Signal-based Communication**: Decoupled components communicate through a robust signal bus system using [SignalBus](https://github.com/Emre-Emiroglu/SignalBus).
* **Scope-based Organization**: Code is logically separated into well-defined scopes:
  * **CrossSceneScope**: Manages features that persist across scenes (audio, currency, settings).
  * **GameScope**: Handles game-specific logic, UI, and game flow.
  * **MainMenuScope**: Controls main menu functionality and transitions.
  * **BootstrapScope**: Handles application initialization.
  * **ApplicationScope**: Manages application-level services and configurations.

### 🎮 Game Systems
* **Game Flow Management**: Structured game initialization, play, win/lose conditions, and session management.
* **Level System**: Complete level progression tracking and management.
* **Currency System**: Built-in virtual currency management with persistence and UI updates.
* **Tutorial System**: Integrated tutorial support with persistence to track completed tutorials.
* **UI Panel System**: Flexible UI panel system with mediators connecting UI components to business logic.
* **Audio Management**: Comprehensive audio system with configurable music and sound effects, with volume controls.

### 🧰 Development Tools
* **StartupSceneLoader**: Unity Editor tool that automatically loads the first scene in build settings when entering Play Mode.
* **ScriptableObject-based Settings**: Game settings and configurations stored as ScriptableObjects for easy editing.
* **Persistent Data Storage**: Save game progress and settings with [PersistentData](https://github.com/Emre-Emiroglu/PersistentData).
* **Object Pooling**: Efficient object reuse with [Pool](https://github.com/Emre-Emiroglu/Pool) for better performance.
* **Scene Management**: Clean API for loading scenes with proper lifecycle management.

### ⚡ Performance & Modern Development
* **Async Programming**: Integration with [UniTask](https://github.com/Cysharp/UniTask) for modern async/await patterns.
* **Optimized Animation**: Integration with [PrimeTween](https://github.com/KyryloKuzyk/PrimeTween) for performant animations.
* **Serialized Dictionary Support**: [AYellowpaper-SerializedDictionary](https://github.com/ayellowpaper/SerializedDictionary) for editor-friendly dictionary serialization.

## 🔗 Dependencies
This template uses several powerful packages (all installed through `Packages/manifest.json`):
* **[ModelViewMediatorController](https://github.com/Emre-Emiroglu/ModelViewMediatorController)**: MVC architecture implementation.
* **[PersistentData](https://github.com/Emre-Emiroglu/PersistentData)**: Data persistence solution.
* **[Pool](https://github.com/Emre-Emiroglu/Pool)**: Object pooling system.
* **[SignalBus](https://github.com/Emre-Emiroglu/SignalBus)**: Signal system for decoupled communication.
* **[Utilities](https://github.com/Emre-Emiroglu/Utilities)**: General utilities for game development.
* **[AbilitySystem](https://github.com/Emre-Emiroglu/AbilitySystem)**: Data-driven abilities with context and ticking support.
* **[SkillSystem](https://github.com/Emre-Emiroglu/SkillSystem)**: Unlockable skills and skill trees.
* **[TopDownCharacterController](https://github.com/Emre-Emiroglu/TopDownCharacterController)**: Modular top-down character controller (Input System).
* **[TaskManagement](https://github.com/Emre-Emiroglu/TaskManagement)**: Task scheduling and management.
* **[GameStudioKit](https://github.com/Emre-Emiroglu/GameStudioKit)**: Agent-based AI game studio for Claude Code (editor-only).
* **[DesignPatterns](https://github.com/Emre-Emiroglu/DesignPatterns)**: Reusable design pattern base types.
* **[Helpers](https://github.com/Emre-Emiroglu/Helpers)**: Helper utilities.
* **[ProDebug](https://github.com/Emre-Emiroglu/ProDebug)**: Debug logging tools.
* **[VContainer](https://github.com/hadashiA/VContainer)**: Lightweight dependency injection framework.
* **[UniTask](https://github.com/Cysharp/UniTask)**: Efficient async/await implementation for Unity.
* **[PrimeTween](https://github.com/KyryloKuzyk/PrimeTween)**: High-performance tweening library.
* **[AYellowpaper-SerializedDictionary](https://github.com/ayellowpaper/SerializedDictionary)**: Serializable dictionary solution.

The packages from AbilitySystem to ProDebug are installed and ready to use but are not referenced by the template code yet; add their runtime assembly to `CoreGameTemplate.Runtime.asmdef` when you start using one.

## 🤖 Using with AI assistants (Claude Skill)
The project ships an [Agent Skill](https://docs.claude.com/en/docs/agents-and-tools/agent-skills/overview) in
`core-game-template/.claude/skills/core-game-template/` (mirrored in `.agents/skills/` for other agents) that teaches AI
coding assistants how this template is built: the scope hierarchy, the boot and scene flow, every signal, the
Model/View/Mediator/Controller layers, the UI panel system, persistence, audio/settings and the project's code style.

The skill contains:
- `SKILL.md` – rules, workflow, package skill index and troubleshooting table
- `references/architecture.md` – layout, scopes, boot flow, signal catalogue, features, UI panels, persistence, audio, helpers, editor settings, packages
- `references/recipes.md` – step-by-step recipes (new signal, UI panel, button, persisted model, currency, sound, game-over hooks, cross-scene service, scene, widget scope, using the other packages, injected scene objects, tweens/async, starting a new game)
- `templates/` – starting points for signals, settings, persistent models, panel views, activation/button controllers, mediators, handlers and scene scopes
- `scripts/sync-package-skills.sh` – copies the skills shipped by every `com.emreemiroglu.*` package (their `Skills~` folders) into `.claude/skills`

**Claude Code** picks the skill up automatically when you work in this repository. To also load the package skills, run
once from `core-game-template/` after Unity has resolved the packages (the copies are git-ignored):

```bash
bash .claude/skills/core-game-template/scripts/sync-package-skills.sh
```

**Claude.ai / Claude Desktop** – zip the `core-game-template` skill folder and upload it under *Settings → Capabilities → Skills*.

Then just ask, e.g. *"Add a pause panel to the game scene"*, *"Give the player 50 coins on win"*, *"Persist the best score"*
or *"Add a Gem currency"*.

## 🎬 AI game studio (GameStudioKit)
The template ships with the [GameStudioKit](https://github.com/Emre-Emiroglu/GameStudioKit) studio installed at the
repository root: departments of Claude Code agents (design, engineering, art, technical art, audio, QA,
publishing) with you as **Head of Studio**, taking a game from concept through GDD, TDD and backlog to
development, asset generation and release. The stack profile `core-game-template` teaches the studio this
template's architecture.

1. Start Claude Code in the repository root (not in `core-game-template/`): `claude --agent producer`.
2. Run `/studio-start` once: it fills in `Studio/head-of-studio.md` (language, testing mode, rigor, art style,
   generation providers and budgets) with you.
3. Then `/brainstorm` → `/gdd` → `/tdd` → `/backlog` → `/dev-task <ID>`; `/studio-status` any time.
4. Follow progress in Unity: *Tools → GameStudioKit → Studio Dashboard*; *Sync Backlog to TaskManagement*
   mirrors the backlog into the TaskManagement project *Studio Backlog*.

The hooks in `.claude/settings.json` need Python 3. To update the studio after updating the package, run
*Tools → GameStudioKit → Studio Setup*; files you changed are kept. See the GameStudioKit README for details.

## 🩹 Troubleshooting
* **`error CS0234: The type or namespace name 'Runtime' does not exist in the namespace 'AbilitySystem'`** (or `SkillSystem`) from `Library/PackageCache`: older versions of AbilitySystem, SkillSystem, DesignPatterns and TopDownCharacterController reused the asset GUIDs of Utilities / Pool, so Unity bound their assembly references to the wrong package. Use AbilitySystem 1.2.1+, SkillSystem / DesignPatterns / TopDownCharacterController 1.1.1+ (the locked versions in `packages-lock.json`); if Unity still shows the error, close Unity, delete `Library/PackageCache` and reopen.
* **Second Play session behaves differently**: Domain Reload is disabled (Enter Play Mode Options). Reset static fields in a `[RuntimeInitializeOnLoadMethod(RuntimeInitializeLoadType.SubsystemRegistration)]` method.
* **Play starts in the wrong scene**: check *Tools → CoreGameTemplate → StartupSceneLoader* and that `Bootstrap` is scene 0 in Build Settings.

## 🔄 Versioning & Updates
The template is continuously improved with new features and optimizations. Check the [release page](https://github.com/Emre-Emiroglu/CoreGameTemplate/releases) for the latest updates.

## 📄 License
This project is licensed under the [MIT License](LICENSE.md) see the LICENSE file for details.

## 🙏 Acknowledgments
Special thanks to the developers of VContainer, UniTask, PrimeTween, AYellowpaper-SerializedDictionary, and the Unity community for their invaluable resources and tools.

## 📬 Contact
Emre Emiroglu - [GitHub Profile](https://github.com/Emre-Emiroglu)

Project Link: [https://github.com/Emre-Emiroglu/CoreGameTemplate](https://github.com/Emre-Emiroglu/CoreGameTemplate)
