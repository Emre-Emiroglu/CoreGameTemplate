---
name: bug
description: Bug intake of the GameStudioKit studio — turns a problem the Head of Studio describes (or a log, crash or failing test) into a reproducible BUG-NNN entry in Studio/QA/bugs.md with severity and priority, investigates the likely cause with the qa-tester, and offers the fix through /dev-task BUG-NNN. Use when the user reports a bug, a crash, wrong behaviour or a failing test, or asks to triage or list bugs.
argument-hint: "[description | BUG-ID | list]"
---

# /bug

Run in the main session (producer). Follow the studio protocol (`studio-protocol` skill).

## Modes

- **list** (or no argument with an existing database): open bugs by severity and priority from the summary
  table; read-only.
- **BUG-ID**: show the entry and its log; offer `/dev-task BUG-ID` or re-triage.
- **description**: new bug — below.

## New bug

1. Ask only what is missing for reproduction (AskUserQuestion, one round): what happened, what was
   expected, how often, which build/device, steps if known. Logs, screenshots or a pasted stack trace help.
2. Delegate to `qa-tester` (Write: a new entry in `Studio/QA/bugs.md`; create the file from the template
   `bugs.md` if missing): write the entry, check duplicates, investigate read-only (logs, code, recent
   changes in `git log`) and propose severity and the suspected area. Without the QA department, do this
   yourself with the same format.
3. Confirm severity/priority with the Head of Studio. Critical → offer to fix now.
4. Update `active.md` if it changes the current focus.

## Fix

Fixes run through `/dev-task BUG-NNN`: the lead-programmer assigns the owner; done = fix + review (+ a
regression test as `testing` requires, protocol section 9); then status `fixed`, and the reproduction steps
are re-run by the Head of Studio or `qa-tester` (`verified` or `reopened`).
