<!-- GameStudioKit:begin (managed by the GameStudioKit installer; edit outside these markers) -->
## GameStudioKit studio

This repository runs an agent-based game studio installed by the GameStudioKit Unity package. The user
is the Head of Studio: read `Studio/head-of-studio.md` first (language, stack profile, rigor, approval
policy) and ask before decisions the profile reserves for them. Studio documents live in `Studio/`;
workflow skills in `.agents/skills/`; templates, stack profiles and knowledge in `.claude/gamestudiokit/`.
Session state: `Studio/Production/active.md`. Workflow: concept → GDD (`Studio/Design/`) → TDD
(`Studio/Technical/`) → backlog of ID'd tasks (`Studio/Production/backlog.md`) → one task at a time
(done = code + review + the profile's testing mode: a manual check by the user, or tests), following the stack profile.
<!-- GameStudioKit:end -->
