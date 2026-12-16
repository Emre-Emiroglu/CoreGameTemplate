---
name: studio-start
description: First-run setup of the GameStudioKit studio — inspects the repository (Unity projects, stack, packages, generation providers, existing studio documents), asks the Head of Studio only what it cannot detect, and writes Studio/head-of-studio.md and Studio/Production/active.md after their approval. Use when the studio is new, the Head of Studio profile is missing or empty, or the user wants to review or change their profile (language, stack profile, rigor, art style, platforms, modules, generation budget, approvals).
argument-hint: "[review]"
---

# /studio-start

Set up the studio with the Head of Studio. Run in the main session (the producer): only the main session
can ask questions. Follow the studio protocol (`studio-protocol` skill).

## 1. Inspect (no questions yet)

1. Run `bash .claude/skills/studio-start/scripts/detect-project.sh` (or `.agents/skills/…`). It prints
   observations only; you interpret them.
2. Read `Studio/head-of-studio.md` if it exists. **Filled profile** (`head_of_studio` set) → show it as
   a short table and ask what to change; edit only those keys, then go to step 4. Same for argument `review`.
3. Interpret the observations:

| Observation | Proposed value |
|---|---|
| `dep_vcontainer` + `dep_signalbus` + `dep_modelviewmediatorcontroller` all `yes` | `stack_profile: core-game-template` |
| anything else | `stack_profile: generic-unity` (say what you saw, e.g. Zenject) |
| `dep_2d_packages: yes`, no 3D content | `art_style: 2d`; otherwise ask |
| `application_identifiers` lists Android / iPhone with a non-template id | those `platforms` |
| `dep_unity_ai_generators: yes` | provider `unity-ai` available |
| `mcp_<provider>: configured` or `cli_ludo: yes` / `cli_meshy: yes` | that provider likely set up (verify in `/generate-asset`) |
| `python3: no` | `local` placeholders and the studio hooks (session state, write guards) need Python 3 — tell the Head of Studio |
| several Unity projects | ask which one the studio works on |
| `runtime_scripts` > 0 or files under `Studio/Design` | existing project; otherwise new |

`project.state`: `new` (empty or template-only project, new game), `existing` (game in progress) or
`template` (the repository is a template or package being developed, e.g. CoreGameTemplate itself).

## 2. Ask (at most three AskUserQuestion calls, up to four questions each)

Ask only what is not detected. Put the detected or recommended value first and mark it "(Recommended)".
Each question must be understandable on its own. Typical rounds:

1. **You and the project** — how the studio should address you; conversation language; studio document
   language; project state (new game / existing game / template development).
2. **How we work** — rigor (`minimal` light, recommended for small teams and early prototypes /
   `standard` / `full`); testing (`manual` — no test code, you check each task by hand, recommended /
   `critical` — tests only for risky logic such as saves and economy / `full` — tests for all logic);
   art style (2d / 3d / both); target platforms; genre (free text via "Other").
3. **Modules and generation** — optional modules (multi-select: UA creative producer, network
   programmer, AI programmer, Narrative & Localization); generation providers (multi-select: Ludo AI,
   Meshy, ElevenLabs, Unity AI, local placeholders only — mark the detected ones); paid approval
   (`batch` recommended / `every-call` / `within-budget`) and a per-session credit budget per chosen
   provider; approval policy for studio documents and for code/assets (`ask` recommended for both).

Skip a round entirely when everything in it is detected or already set. Free-text answers come through
the automatic "Other" option.

## 3. Confirm

Show the complete profile as a table (value + where it came from: detected / your answer / default) and
the list of files to write. Ask for a yes. Nothing is written before it.

## 4. Write

- `Studio/head-of-studio.md` — keep the file's comments and the "Notes for the studio" section; fill the
  front matter. Keys: `studio_name`, `head_of_studio`, `language`, `document_language`,
  `stack_profile`, `rigor`, `testing`, `art_style`, `platforms`, `genre`, `project` (`state`, `unity_project`,
  `unity_version`), `modules`, `generation`, `approvals`.
- `Studio/Production/active.md` — phase (`Concept` for a new game; for an existing game ask which phase
  it is in, or `Development`), current focus, the setup as the first "Last decisions" entry, next step.

### Provider setup (only for providers chosen and not yet set up)

Show the setup from each provider file (`.claude/gamestudiokit/providers/<provider>.md`) as steps for the
Head of Studio. With their approval you may:
- add the hosted MCP servers to the project's `.mcp.json` (server URLs only — **never keys or tokens**):
  `claude mcp add --transport http --scope project meshy https://mcp.meshy.ai/mcp` and
  `claude mcp add --transport http --scope project elevenlabs https://api.elevenlabs.io/v1/mcp`; sign-in
  then happens with `/mcp` (OAuth) by the Head of Studio, after a restart of the session;
- run `npm install -g @ludoai/cli` / `npm install -g meshy-cli` when npm exists, and start the Ludo
  sign-in with `ludo login --no-wait` (the Head of Studio approves the code in the browser; then
  `ludo login --continue`).
Accounts, plans, payments and keys are always the Head of Studio's; record what is still missing in
`active.md` and use `local` until then.

## 5. Next step

Recommend exactly one, in the Head of Studio's language:

| Situation | Next step |
|---|---|
| New game, no concept | `/brainstorm` |
| `Studio/Design/concept.md` exists | `/gate-check concept` |
| Existing game without studio documents | Ask the creative-director to write `concept.md` from the game as it is, then `/gate-check concept` |
| Template development | Describe the change you want; the producer routes it |

Mention once that the studio works best started as `claude --agent producer` from the repository root.
