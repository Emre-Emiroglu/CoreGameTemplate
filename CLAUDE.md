# CoreGameTemplate

Unity 6000.7 mobile game template. The Unity project is in `core-game-template/`; all game code is in
`core-game-template/Assets/Scripts/Runtime` (assembly `CoreGameTemplate.Runtime`), editor tools in
`Assets/Scripts/Editor`.

- Before changing game code, use the `core-game-template` skill
  (`core-game-template/.claude/skills/core-game-template/SKILL.md`): VContainer scopes, SignalBus signals,
  Model/View/Mediator/Controller layers, persistence, UI panels and the code style are described there.
- For Unity CLI work (build, test, run C# in the Editor) use the `unity-cli` skill.
- Packages under `Library/PackageCache` are read-only; each `com.emreemiroglu.*` package has its own skill in
  `Skills~/` (index in the `core-game-template` skill).
- `.claude/skills/core-game-template` and `.agents/skills/core-game-template` are copies of each other: change both.
- Every change goes into `CHANGELOG.md` (Keep a Changelog style: Added / Changed / Fixed / Removed).
