---
name: studio-status
description: Status report of the GameStudioKit studio — phase, gates passed, documents and their state, backlog progress per milestone and owner, blocked tasks, open decisions for the Head of Studio and the one next step, read from the Studio/ documents without changing anything. Use when the user asks where the project stands, what's next, what is blocked, or for a summary after a break.
argument-hint: "[short | full]"
---

# /studio-status

Run in the main session (producer). Read-only: change nothing, delegate nothing.

## Read

1. `Studio/head-of-studio.md` (front matter only) and `Studio/Production/active.md`.
2. Gate records: list `Studio/Production/gates/` (gate, date, decision line).
3. Documents: which exist among `Studio/Design/concept.md`, `gdd.md`, `systems/`, `levels/`,
   `economy.md`, `ux.md`, `Studio/Technical/tdd.md`, `budgets.md`, `risks.md`, `adr/`, the art and audio
   bibles and asset lists, `Studio/QA/` (test plan, open bugs by severity, last QA pass verdict),
   `Studio/Publishing/` (phase documents, latest KPI results); their `Status:`
   line (Grep `^> Owner`), and `git log -1 --format=%cs -- <file>` when in a git repository.
4. Backlog: count tasks by status per milestone and per owner from the summary tables (Grep the table
   rows, don't read every task). List `blocked` tasks with their reason and the next ready tasks
   (`todo` with all dependencies `done`).

## Report (in the Head of Studio's language)

`short` (default):
```
Phase: … (last gate: … on …)
Milestone: … — done x / total y (in progress: …; blocked: …)
Open decisions: …
Next step: …
```

`full` adds: the documents table (document, status, last change), tasks per owner, blocked tasks with
reasons, ADRs with status, and inconsistencies found (e.g. `active.md` says a task is in progress but
the backlog says done; a document changed after its gate passed). Offer to fix inconsistencies — that
is a separate, approved step.
