# Changelog

## [1.2.0] - 2026-12-16

### Added
- GameStudioKit package (`com.emreemiroglu.gamestudiokit`) and its studio installed at the repository root: `.claude/agents`, `.claude/skills` (workflow skills), `.claude/rules`, `.claude/hooks`, `.claude/gamestudiokit` (templates, stack profiles, providers, install manifest), `.claude/settings.json` (studio hooks), `.agents/skills` mirror, `AGENTS.md`, and the `Studio/` documents with the Unity project prefilled in `Studio/head-of-studio.md`
- GameStudioKit block in `CLAUDE.md`; `unity-game-studio-kit` in the package skill index
- README: AI game studio section

### Changed
- N/A

### Fixed
- N/A

### Removed
- N/A

## [1.1.0] - 2026-12-15

### Added
- **Claude Agent Skill** (`core-game-template/.claude/skills/core-game-template`, mirrored in `.agents/skills`): teaches AI assistants how to build features the template way
  - `SKILL.md`: rules (scopes, signals, lifecycle, layers, persistence, UI panels, append-only enums, Domain Reload, editor-only code, assembly references, code style), workflow, package skill index and troubleshooting table
  - `references/architecture.md`: project layout, scope hierarchy, boot and scene flow, signal catalogue, features, UI panel system, persistence, audio/settings, project helpers, editor settings and packages
  - `references/recipes.md`: step-by-step recipes for common changes
  - `templates/`: starting points for signals, settings, persistent models, panel views, controllers, mediators, handlers and scene scopes
  - `scripts/sync-package-skills.sh`: copies the skills shipped by the `com.emreemiroglu.*` packages into `.claude/skills` (the copies are git-ignored)
- AbilitySystem, SkillSystem, TopDownCharacterController, TaskManagement, DesignPatterns, Helpers and ProDebug packages
- README: scope hierarchy, project layout, AI assistant section, troubleshooting

### Changed
- Unity 6000.7.0f1 and updated package versions
- `packages-lock.json` pins AbilitySystem 1.2.1, SkillSystem 1.1.1, DesignPatterns 1.1.1 and TopDownCharacterController 1.1.1
- `CurrencyMediator` removes only its own button listeners instead of `RemoveAllListeners()`

### Fixed
- `CS0234: The type or namespace name 'Runtime' does not exist in the namespace 'AbilitySystem' / 'SkillSystem'` in the packages' Editor assemblies: those packages shared asset GUIDs with Utilities / Pool, so their GUID references resolved to the wrong assembly (fixed in the packages, versions above)
- Player builds failed because `ApplicationHandler` had `using UnityEditor;` outside `#if UNITY_EDITOR`
- With Domain Reload disabled, the second Play session declared signals on the previous session's `SignalBus` (static cache in `SignalBusContainerBuilderExtension` is now reset on play and in `RegisterSignalBus`)
- `SettingsMediator` could not remove its settings button listeners (lambdas); the listeners are now stored and removed
- `CurrencyModel` threw `KeyNotFoundException` when a save file was missing a currency type added later; missing types get their default value and unknown types start at 0; `CurrencyDisplayController` skips currency types without a text
- `StartupSceneLoader` threw with an empty Build Settings scene list, compared scene paths with `Contains`, and reopened a deleted or already-open previous scene

### Removed
- N/A

## [1.0.0] - 2026-01-29

### Added
- MVC Architecture implementation with scope-based organization
- Core game systems:
  - Level progression tracking and management
  - Currency system with persistence
  - Tutorial system with progress tracking
  - UI panel system with the mediator pattern
  - Audio management with configurable settings
- Development toolset:
  - StartupSceneLoader for editor
  - ScriptableObject configuration system
  - Scene management API
  - Advanced debugging tools
- Integrated packages:
  - ModelViewMediatorController, PersistentData
  - Pool, SignalBus, Utilities
  - VContainer for dependency injection
  - UniTask for async operations
  - PrimeTween for optimized animations
  - AYellowpaper-SerializedDictionary
- Complete project documentation and example scenes

### Changed
- N/A

### Fixed
- N/A

### Removed
- N/A