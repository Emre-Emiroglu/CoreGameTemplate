---
name: gdd
description: GDD phase of the GameStudioKit studio — the Game Design department (game-designer with systems, level, economy and UX designers) turns the approved concept into Studio/Design/gdd.md plus system documents in Studio/Design/systems/, with the Head of Studio's decisions collected first. Use after the concept gate passes, to write or extend the Game Design Document, to add or change a system in the GDD, or when the user asks to design the game in detail.
argument-hint: "[system or section to add/change]"
---

# /gdd

Run in the main session (producer). Follow the studio protocol (`studio-protocol` skill). Read
`Studio/head-of-studio.md` (rigor, document language, genre, platforms) and `Studio/Production/active.md`.

## 1. Check the inputs

- `Studio/Design/concept.md` must exist. If the concept gate has no approved record in
  `Studio/Production/gates/`, say so and recommend `/gate-check concept` first; continue only if the
  Head of Studio insists (record that in `active.md`).
- With an argument (a system or section): this is a **change** — go to section 5.
- If `Studio/Design/gdd.md` exists without an argument: ask whether to continue it, revise it or start
  over (the old one renamed `gdd-<yyyy-mm-dd>.md`).
- `game-designer` missing from `.claude/agents/` → protocol "Missing agents".

## 2. Outline first

Delegate to `game-designer`: **no files written**; return the proposed systems table (ID, system,
summary, pillar, own document yes/no, priority), the screens list, a milestone scope with cut
candidates, and the design questions the Head of Studio must answer (core loop details, controls,
progression model, economy yes/no, monetization model, level structure).

## 3. Decide

Present the outline in the Head of Studio's language. Ask with AskUserQuestion — up to four questions
per call, recommended option first, at most two rounds: systems in/out and priority, the open design
questions, and approval to write the listed files (per `approvals.studio_documents`; at `ask`, the
outline is the summary they approve).

## 4. Write

Delegate to `game-designer` with a brief whose **Write** list is exactly the approved files:
`Studio/Design/gdd.md`, `Studio/Design/systems/<system>.md` for the approved systems, and, when in
scope, `Studio/Design/levels/progression.md`, `Studio/Design/economy.md`, `Studio/Design/ux.md`.
Context: the Head of Studio's answers verbatim. The game-designer delegates to its specialists and
integrates. Templates: `.claude/gamestudiokit/templates/gdd.md` and `system.md`.

Read the hand-back; put its "Decisions for the Head of Studio" to them (batched). Changes requested →
one more round with the game-designer, same Write list.

## 5. Changing an existing GDD

Delegate to `game-designer` to propose the change (no files): affected sections and system documents,
and the impact on other documents (TDD, backlog, art/audio lists). Ask for approval, then delegate the
write. If the TDD or backlog exists, list the affected sections/tasks and offer to route them
(`lead-programmer` for the TDD, the producer updates the backlog).

## 6. Record and next step

Update `active.md` (phase GDD, decisions, files). Next step: `/gate-check gdd` when the GDD is complete,
then `/tdd`.
