---
name: playtest
description: Playtest workflow of the GameStudioKit studio — prepares a playtest (goals, script, observation sheet, build checklist) with the qa-lead and game-designer, the Head of Studio runs it with real players, then turns their notes into findings, a Studio/QA/playtests/ report and decisions (fix now, backlog, ignore). Use before the prototype gate, after big design changes, when the user wants to test fun, clarity or the first-time experience, or has playtest notes to process.
argument-hint: "[prepare | report <notes>]"
---

# /playtest

Run in the main session (producer). Follow the studio protocol (`studio-protocol` skill). Agents never
pretend to have watched players: observations come from the Head of Studio.

## Prepare

1. Ask the Head of Studio (one AskUserQuestion round): what to learn (up to three questions), players
   (who, how many, new or returning), format (in person, remote, recorded).
2. Delegate to `qa-lead` (with the game-designer as consultant, no extra files): Write
   `Studio/QA/playtests/<yyyy-mm-dd>-<topic>.md` from the template `playtest.md` — goals, script, build
   checklist (fresh install, analytics debug on), observation sheet, questions after play.
3. Hand the Head of Studio the script and sheet.

## Report

1. The Head of Studio pastes or describes notes (or adds them to the file).
2. Delegate to `qa-lead`: fill Observations and Findings (with how many players showed each), map findings
   to pillars/systems, recommend; `game-designer` reviews design implications (no files).
3. Ask the Head of Studio per finding: fix now (→ design change through `/gdd`, or a task/bug) / backlog /
   ignore. Record decisions in the report and `active.md`.
