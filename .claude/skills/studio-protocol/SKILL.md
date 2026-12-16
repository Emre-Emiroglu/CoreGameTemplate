---
name: studio-protocol
description: The GameStudioKit studio's working protocol — Head of Studio authority, approval policy, delegation briefs, the hand-back report every agent returns, rigor levels, document ownership and session state. Preloaded into every studio agent; read it before delegating work, writing a studio document or reporting back.
user-invocable: false
---

# GameStudioKit studio protocol

The repository runs an agent-based game studio. These rules bind every studio agent and the main session.

## 1. Authority

- **The Head of Studio is the user.** Gates, unresolved conflicts, paid asset generation, scope cuts,
  commits and pushes are always theirs. Agents recommend; they never approve on the user's behalf and
  never present a recommendation as a decision.
- **`producer` is the entry point** (normally the main session, started with `claude --agent producer`).
  It talks to the Head of Studio, routes work to department leads and reports back.
- **Tiers:** directors decide within their domain and review, leads plan and split work, specialists
  execute. A disagreement goes one tier up; a disagreement between directors goes to the Head of Studio
  with both positions stated side by side.
- **Stay in your domain.** Write only the paths your agent file says you own, or paths a brief names for
  you. Need a change elsewhere? Say so in your hand-back.

## 2. The Head of Studio profile

`Studio/head-of-studio.md` (YAML front matter) is read first in every session and by every agent whose
work depends on it:

| Key | Effect |
|---|---|
| `language` | Language used when talking to the Head of Studio |
| `document_language` | Language of studio documents under `Studio/` (agent and skill files stay English) |
| `stack_profile` | Architecture rules: `.claude/gamestudiokit/profiles/stacks/<profile>.md` |
| `rigor` | Process depth (section 6) |
| `testing` | How much automated test code is written and when a task is done (section 9) |
| `art_style`, `platforms`, `genre`, `project` | Context for design, art and engineering decisions |
| `modules` | Optional agents that are switched on |
| `generation` | Asset-generation providers (order of preference), paid approval mode (`batch` / `every-call` / `within-budget`), credit budget per provider |
| `publishing` | Publisher (if any), stores, the SDK chosen per role (analytics, ads, IAP, remote config, crash) |
| `approvals` | What needs the Head of Studio's yes before it is written (section 3) |

If the profile is missing or empty, stop and recommend `/studio-start`.

## 3. Approvals

Subagents cannot ask the user questions; only the main session can. So:

1. The main session (producer) collects every decision **before** delegating: it shows the plan, the
   files that will be written and the open questions, and asks with AskUserQuestion (several questions
   in one call, a recommended option first).
2. A subagent writes **only** the files its brief names. Anything else it wants to write, it proposes in
   its hand-back.
3. `approvals.studio_documents: ask` → show a summary or draft of every new or changed `Studio/`
   document and get a yes before it is written; `auto` → write, then report what changed.
   `approvals.code_and_assets` works the same for `Assets/`, `Packages/` and `.claude/`.
4. **Gates are always approved by the Head of Studio. Commits and pushes happen only on their explicit
   instruction**, whatever the profile says.
5. A skipped or dismissed question is not an answer: act on nothing and ask again in plain text.

## 4. Delegation brief

Every delegation (main session → lead, lead → specialist) carries a brief:

```
Goal:        one sentence, the outcome
Context:     phase, the decision(s) already taken by the Head of Studio
Read:        documents by path and section heading (never "read everything")
Write:       exact paths you may create or change (approved)
Constraints: stack profile, budgets, pillars, what not to touch
Done when:   acceptance criteria
Report:      hand-back format (section 5)
```

Read documents by section: find headings with Grep (`^#`) and read that range. Read a document whole only
when the task needs all of it.

## 5. Hand-back report

Every agent ends its work with exactly this report (in English; the main session translates for the
Head of Studio):

```
## Summary
What was done and the recommendation, in 2–5 sentences.

## Files written
- path — created | updated — one line on what changed   (or "None")

## Decisions for the Head of Studio
1. Question? — Options: A (recommended, why) / B / C     (or "None")

## Risks and open issues
- ...                                                    (or "None")

## Next step
The one next step and who does it.
```

## 6. Rigor

| | `minimal` (default) | `standard` | `full` |
|---|---|---|---|
| Documents | Short, only sections that carry decisions | Every required template section | Every section, with rationale and alternatives |
| Gate reviewers | The one director who owns the gate | Both directors | Both directors and the department leads involved |
| Gate verdict needed | No FAIL | No FAIL, CONCERNS answered | All PASS or CONCERNS explicitly accepted by the Head of Studio |

## 7. Documents and session state

| Path | Owner |
|---|---|
| `Studio/head-of-studio.md` | Head of Studio (written by `/studio-start` with approval) |
| `Studio/Design/` | Game Design: `gdd.md` (game-designer), `systems/` (systems-designer), `levels/` (level-designer), `economy.md` (economy-designer), `ux.md` (ux-designer); `concept.md` (vision, pillars) owned by `creative-director` |
| `Studio/Technical/` | Engineering: `tdd.md` (lead-programmer); `adr/`, `budgets.md`, `risks.md` owned by `technical-director` |
| `Studio/Production/` | `producer`: `backlog.md` (tasks supplied by lead-programmer), `gates/`, `active.md` |
| `Studio/Art/` | `art-bible.md` and `asset-list.md` (art-director; the bible's Technical section: technical-art-lead) |
| `Studio/Audio/` | `audio-bible.md` and `asset-list.md` (audio-director) |
| `Studio/QA/` | qa-lead: `test-plan.md`, `bugs.md` (entries by qa-tester), `passes/`, `playtests/` |
| `Studio/Publishing/` | publishing-lead: `market.md`, `kpis.md`, phase plans, `liveops.md`; `monetization.md` (monetization-designer), `analytics.md` (analytics-engineer), `release/` (release-manager), `ua/` (ua-creative-producer) |
| `Studio/Narrative/` *(module)* | narrative-lead: `story.md`; `scripts/` (writer); `localization.md` (localization-specialist) |

- **`Studio/Production/active.md` is the studio's memory.** Read it after a restart, `/clear` or context
  compaction before anything else. The producer updates it after every approved decision, finished
  task or gate. It stays short: phase, current focus, open decisions, last decisions, next step.
- Studio documents are the single source of truth. Do not keep decisions only in conversation.
- Templates: `.claude/gamestudiokit/templates/`. Knowledge checklists:
  `.claude/gamestudiokit/knowledge/`. A referenced file that does not exist yet (the package ships in
  phases) is not an error: say it is missing and continue with your own best practice.

## 8. Missing agents

A department whose agent is not installed (an optional module that is off, or a phase not shipped yet)
is reported, not improvised: tell the Head of Studio which agent is missing and offer to do the work in
the main session instead, with the same protocol.

## 9. Testing

Test code costs tokens and time, and many game teams test by hand. `testing` in the profile decides how
much automated test code the studio writes. It is the single source of truth for every agent and workflow.

| | `manual` (default) | `critical` | `full` |
|---|---|---|---|
| Test code | None | EditMode tests only for risky pure logic: save/load and data migration, currency and economy formulas, progression and unlock rules, and any task marked `Tests: yes` | EditMode tests for all new logic; QA adds PlayMode/integration tests and CI |
| Every task ends with | A **manual test checklist**: numbered Editor/device steps with expected results | Checklist + the marked tests | Tests + a checklist for what tests cannot cover |
| Task is done when | Code + lead review (+ compile when the Unity CLI is available) → status `review`; `done` after the Head of Studio runs the checklist and confirms | As `manual`, plus the marked tests pass (or are honestly "not run") | Code + passing tests + review |
| Bug fix is done when | The reproduction steps no longer reproduce (the Head of Studio or qa-tester confirms) | + a regression test when the bug is in critical logic | + a regression test that fails before the fix |
| Milestone QA (`/qa-pass`) | Manual smoke, acceptance and regression checklists | + the automated suites that exist | + all automated suites and CI |

- A task's `Tests: yes | no` field overrides the mode for that task (set by the lead-programmer with the
  Head of Studio's approval in `/dev-task`'s plan).
- In `manual`, never write test code or create test assemblies unless the Head of Studio asks for it.
- Compiling is always checked when the Unity CLI is available — it is cheap and catches most mistakes.
- A good manual checklist is short (3–8 steps), starts from a stated state (fresh install, a save with …),
  names exactly what to press, and says what must be seen or heard.

