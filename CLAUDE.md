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

<!-- GameStudioKit:begin (managed by the GameStudioKit installer; edit outside these markers) -->
## GameStudioKit studio

This repository runs an agent-based game studio installed by the GameStudioKit Unity package.

- **The user is the Head of Studio.** Read `Studio/head-of-studio.md` first: language, stack profile,
  rigor, art style, modules, generation budget and approval policy come from there. Talk to the user in
  the profile's language.
- **The Head of Studio decides.** Gates, unresolved conflicts, paid asset generation, commits and pushes
  always go to the user. Agents propose; they never approve on the user's behalf.
- **`producer` is the entry point.** Start the studio with `claude --agent producer` from this folder (or plain
  `claude` when `.claude/settings.json` sets `"agent": "producer"`); the
  producer talks to the Head of Studio, routes requests to the departments (leads plan and split work,
  specialists execute) and reports back. In a plain session, delegate studio work to `producer` and
  relay its questions. Departments and agents: `.claude/agents/`.
- **Protocol:** the `studio-protocol` skill (approvals, delegation briefs, hand-back reports, rigor).
  First run: `/studio-start`. Workflow: `/brainstorm` → `/gdd` → `/tdd` → `/backlog` → `/dev-task <ID>`,
  with `/gate-check` between phases and `/studio-status` any time. Art and audio: `/art-bible`, `/asset-list`,
  `/generate-asset`, `/asset-review`. Quality and release: `/bug`, `/qa-pass`, `/playtest`, `/soft-launch`,
  `/launch`, `/liveops`.
- **Session state:** `Studio/Production/active.md`. Read it after a restart or context compaction; keep it current.
  The Head of Studio follows it in Unity (*Tools → GameStudioKit → Studio Dashboard*) and may paste lines
  from there: "Manual test of CORE-02 passed — set it to done." is their confirmation for a task in `review`.
  Keep the templates' table and field layout so the dashboard can read the documents.
- **Studio documents** live in `Studio/` (Design, Technical, Production, Art, Audio). Templates, stack
  profiles, knowledge checklists and generation providers: `.claude/gamestudiokit/`.
- Stay in your domain: never change files another department owns without delegation.
- **Hooks** (`.claude/hooks/gamestudiokit/`, need Python 3) add the studio state at session start and ask
  the Head of Studio before protected writes (installed files, `.meta` GUIDs, secrets, `ProjectVersion.txt`,
  another department's documents). Treat a hook's question or note as the protocol speaking: explain, do not
  work around it.
<!-- GameStudioKit:end -->
