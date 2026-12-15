---
name: localize
description: Localization workflow of the GameStudioKit studio (optional module narrative_localization) — the localization-specialist sets up or extends the localization pipeline (languages, Unity Localization string tables, keys with context, glossary, fonts, pseudo-localization) in Studio/Narrative/localization.md, the writer prepares source strings, code changes run as backlog tasks, and translations are exported/imported for the Head of Studio's translators. Use to add a language, move hard-coded text into string tables, prepare translation files, or check text fit. Requires modules.narrative_localization.
argument-hint: "[setup | add <language> | export | import <file> | check]"
---

# /localize

Run in the main session (producer). Follow the studio protocol (`studio-protocol` skill). If
`modules.narrative_localization` is off or the agents are missing → protocol "Missing agents".

- **setup**: `localization-specialist` proposes the system (Unity Localization recommended for new
  projects), languages, key rules and font plan (no files); the Head of Studio decides; then it writes
  `Studio/Narrative/localization.md` and returns backlog task proposals (package, tables, replacing
  hard-coded strings, fonts) for `/dev-task`.
- **add <language>**: font coverage, RTL check (ADR if needed), store listing languages; tasks and a
  translation export.
- **export / import**: files for translators (CSV/XLIFF) with key, source, context, max length; imports
  are validated (missing keys, placeholders, length) before they are written into tables through a task.
- **check**: pseudo-localization run and a list of truncations and hard-coded strings found.

Machine-translated drafts are marked as drafts; shipped languages get human review arranged by the Head
of Studio.
