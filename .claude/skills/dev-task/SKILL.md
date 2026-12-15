---
name: dev-task
description: Runs one backlog task of the GameStudioKit studio end to end — picks the task (by ID or the next ready one), confirms the plan with the Head of Studio, has the owner programmer implement it (with tests only as the profile's testing mode asks), verifies compile/tests with the Unity CLI when available, gets the lead-programmer's review, ends with a manual test checklist, editor steps and a suggested commit message, and marks it done when the testing mode's conditions are met. Use to implement, continue or fix a backlog task such as CORE-03 or a bug such as BUG-007, or when the user says "next task" or "let's code".
argument-hint: "[task or bug ID, e.g. CORE-03, BUG-007]"
---

# /dev-task

Run in the main session (producer). Follow the studio protocol (`studio-protocol` skill). Read
`Studio/head-of-studio.md` and `Studio/Production/active.md`. **When a task is done depends on `testing` in the profile (protocol section 9).**

## 1. Pick the task

- With an ID: find its section in `Studio/Production/backlog.md` (Grep the heading).
- With a `BUG-NNN` ID: the entry in `Studio/QA/bugs.md`. Goal = the bug no longer happens; acceptance =
  the reproduction steps now give the expected result (plus a regression test in `critical` for critical
  logic and always in `full`). Statuses are the bug's (`in-progress` → `fixed`); after the review, `qa-tester` verifies
  (`verified` / `reopened`) when the QA department is installed.
- Without: the first `todo` task of the current milestone whose dependencies are all `done`; show it
  and ask to confirm (or pick another).
- Dependencies not done → say which and offer to run them first. Status `in-progress` in `active.md`
  from an earlier session → check its files and continue rather than restart.
- Owner agent missing → protocol "Missing agents".

## 2. Plan and approve

Delegate to `lead-programmer`, **no files written**: the implementation plan — files to create/change
(exact paths), approach in the stack profile's terms, tests to write **only as `testing` asks** (or the
task's `Tests:` field), the manual test checklist, editor steps expected, risks or questions. Present it in the Head of Studio's language and ask with AskUserQuestion (per
`approvals.code_and_assets`; at `auto` only ask the open questions): approve / change the approach /
not now. Mark the task `in-progress` in the backlog (table and section) and in `active.md`.

## 3. Implement, verify, review

Delegate to `lead-programmer` with Goal = the task, Write = the approved file list, Done when = the
task's acceptance criteria. The lead briefs the owner specialist, gets the code (and tests if the mode
or task asks for them), makes sure it compiles — and that existing tests run — with the Unity CLI when
available (`unity-cli` skill) and reviews (APPROVED / CHANGES REQUIRED, at most two fix rounds).

The hand-back must contain: files written, compile/test results or **not verified**, review verdict and
findings, the manual test checklist, editor steps, suggested commit message. Files outside the approved list → ask the Head of
Studio before accepting them.

## 4. Close

- **APPROVED** (and required tests passed or honestly not runnable):
  - `manual` / `critical` → status `review`. Give the Head of Studio the manual test checklist; when they
    confirm it works, set `done`. A failing step → fix it in the same task (back to step 3) or, if it is
    a separate problem, `/bug`.
  - `full` → status `done` when the tests passed (`review` if the Head of Studio wants to check the editor
    steps first).
  Add a log line: date, verdict, test/compile result, "not verified" when applicable, the Head of
  Studio's confirmation.
- **CHANGES REQUIRED after two rounds** or failing tests → status `blocked` with the reason; offer the
  next step (another round, a spike, a design question).
- Report to the Head of Studio in their language: what was built, compile/test result, the **editor
  steps** and the **manual test checklist** as numbered lists, the **suggested commit message** in a code block, and the next ready
  task. **Commit and push only if the Head of Studio explicitly asks** — then commit exactly the task's
  files with that message.
- Tasks waiting in `review` for the Head of Studio's check are listed in `active.md`; ask about them at
  the start of the next `/dev-task` before starting new work.
- Update `active.md` (last task, next task). When this was the milestone's last open task, suggest
  `/qa-pass`.
