---
name: backlog
description: Backlog phase of the GameStudioKit studio — the lead-programmer breaks the approved TDD into ID'd tasks (e.g. CORE-03) sized for one /dev-task session, with owner, dependencies, GDD/TDD refs and acceptance criteria, and the producer writes Studio/Production/backlog.md after the Head of Studio approves. Use after the TDD gate passes, to create, extend or re-plan the backlog, add tasks for a design change, or reprioritise a milestone.
argument-hint: "[milestone, system or 'replan']"
---

# /backlog

Run in the main session (producer). Follow the studio protocol (`studio-protocol` skill). The backlog
is the producer's document: `Studio/Production/backlog.md` (template
`.claude/gamestudiokit/templates/backlog.md`).

## 1. Check the inputs

- `Studio/Technical/tdd.md` must exist; no approved tdd gate record → recommend `/gate-check tdd` first
  (continue only if the Head of Studio insists, recorded in `active.md`).
- Existing backlog: new tasks get the next free number per prefix; existing IDs are never renumbered or
  reused; tasks that are `done` are never changed; cut tasks keep their ID with status `cut`.

## 2. Breakdown

Delegate to `lead-programmer`, no files written: tasks for the milestone (or the system/argument) from
TDD §3 and §10, in the backlog task format — ID, title, owner, size (S/M), depends on, refs, goal,
acceptance criteria, notes. Rules for the breakdown: one task per `/dev-task` session; foundation tasks
first; every task checkable; acceptance criteria from the system documents; a manual test per task;
"EditMode tests cover …" and `Tests: yes` only where `testing` (protocol section 9) asks for tests.

Check the breakdown yourself: no dependency cycles, every Must system covered, owners exist in
`.claude/agents/` (a missing owner → protocol "Missing agents"), nothing bigger than M.

## 3. Decide

Present the milestone in the Head of Studio's language: goal, task count per area and owner, the
critical path (dependency chain), what is deferred. Ask with AskUserQuestion: approve / change scope
(via "Other") / split into smaller milestones. Approval covers writing `backlog.md`.

## 4. Write

Write `Studio/Production/backlog.md` yourself (summary table per milestone + one section per task,
status `todo`). Keep the table and the task sections in sync.

## 5. Record and next step

Update `active.md`: phase Development, milestone, next task. Next step: `/dev-task` (picks the first
ready task) or `/dev-task <ID>`.
