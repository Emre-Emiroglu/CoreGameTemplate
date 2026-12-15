---
name: qa-pass
description: Milestone QA pass of the GameStudioKit studio — the qa-lead runs the test plan for a milestone (automated EditMode/PlayMode suites through the Unity CLI, acceptance and regression checks, device checklists for the Head of Studio, bug triage) and returns SIGN-OFF, SIGN-OFF WITH KNOWN ISSUES or NO SIGN-OFF, recorded in Studio/QA/passes/. Use when a milestone's tasks are done, before the prototype, soft-launch or launch gates, before a release build, or when the user asks how stable the game is.
argument-hint: "[milestone]"
---

# /qa-pass

Run in the main session (producer). Follow the studio protocol (`studio-protocol` skill).

## 1. Inputs

- Milestone from the argument or `active.md`. Open tasks in it (`todo`, `in-progress`, `blocked`) → list
  them and ask whether to run the pass anyway (it will say so).
- `Studio/QA/test-plan.md` missing → delegate to `qa-lead` to write it first (Write: that file; template
  `test-plan.md`), with the Head of Studio's approval.
- `qa-lead` missing → protocol "Missing agents".

## 2. Run

Delegate to `qa-lead` (Write: `Studio/QA/passes/<milestone>-<yyyy-mm-dd>.md`, `Studio/QA/bugs.md`, and
test files only if a test task was approved). The lead runs, in parallel where possible:
- `test-automation-engineer` (only in `critical`/`full`, protocol section 9): the automated suites that
  exist, with the Unity CLI (or reports why not).
- `qa-tester`: acceptance and regression checks that can be done here; device checklists for the rest.

## 3. Device checks

Show the Head of Studio the device checklist (smoke, FTUE, performance on the low-tier device) and ask
them to run it now or later; record their results in the pass (never fill them in yourself).

## 4. Triage and verdict

Present new bugs with proposed severity/priority and ask the Head of Studio to confirm the priorities
(AskUserQuestion, batched). The qa-lead's verdict and the Head of Studio's acceptance go into the pass file.

## 5. Next step

- SIGN-OFF → the milestone's gate (`/gate-check prototype` etc.) or the next milestone.
- Known issues / no sign-off → P0/P1 bugs into the work queue: `/dev-task BUG-NNN`. Update `active.md`.
