---
name: tdd
description: TDD phase of the GameStudioKit studio — Engineering (lead-programmer, with unity-specialist and performance-engineer) maps the approved GDD to the stack profile in Studio/Technical/tdd.md, the technical-director sets budgets and writes ADRs for expensive decisions, and the Head of Studio decides the open technical questions. Use after the GDD gate passes, to write or revise the Technical Design Document, or when a design change needs a technical plan.
argument-hint: "[system or section to add/change]"
---

# /tdd

Run in the main session (producer). Follow the studio protocol (`studio-protocol` skill). Read
`Studio/head-of-studio.md` (stack profile, rigor, platforms, document language) and `active.md`.

## 1. Check the inputs

- `Studio/Design/gdd.md` must exist; no approved gdd gate record → recommend `/gate-check gdd` first
  (continue only if the Head of Studio insists, recorded in `active.md`).
- `stack_profile` set; the profile file `.claude/gamestudiokit/profiles/stacks/<profile>.md` exists.
- With an argument: a **change** to one system/section — go to section 5.
- `Studio/Technical/tdd.md` exists without an argument → continue, revise or start over.

## 2. Technical outline (parallel)

Delegate both **in parallel**, no files written:
- `lead-programmer`: the TDD outline — stack and conventions found in the project, architecture
  overview, per-system mapping in one line each, implementation order, technical questions for the
  Head of Studio (packages to add, save format, services, platforms).
- `technical-director`: budgets proposal for the target devices (from `budgets.md` template), the
  decisions that need an ADR, the top technical risks.

## 3. Decide

Present both in the Head of Studio's language: the architecture in a few lines, budgets, proposed ADRs,
risks, open questions. Ask with AskUserQuestion (up to four per call, recommended option first, at
most two rounds), including approval of the files to write.

## 4. Write

In parallel:
- `lead-programmer` — Write: `Studio/Technical/tdd.md` (template `tdd.md`). May consult
  `unity-specialist` and `performance-engineer` (no extra files).
- `technical-director` — Write: `Studio/Technical/budgets.md`, `Studio/Technical/risks.md`, and
  `Studio/Technical/adr/NNNN-<title>.md` for each approved ADR (status **Proposed**; accepted after the
  Head of Studio says so).

Then a short consistency pass: the technical-director reviews the TDD against the budgets and ADRs
(no files; verdict and findings). Put findings and decisions to the Head of Studio; fix in one more
round if needed. Accepted ADRs get status **Accepted** with the date.

## 5. Changing an existing TDD

`lead-programmer` proposes the change (no files) with its impact on the backlog (tasks to add, change or
cut) and budgets; ask; then write. Offer to update the backlog with `/backlog`.

## 6. Record and next step

Update `active.md`. Next step: `/gate-check tdd`, then `/backlog`.
