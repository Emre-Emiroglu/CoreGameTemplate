---
name: asset-list
description: Asset planning workflow of the GameStudioKit studio — the art-director and/or audio-director turn the GDD content list, UX screens and feedback table into ID'd asset lists (ART-NNN, SFX-NNN, MUS-NNN, VO-NNN) with specs, final paths, providers, prompts and acceptance criteria in Studio/Art/asset-list.md and Studio/Audio/asset-list.md, approved by the Head of Studio. Use after the art or audio bible, when the GDD adds content, or to plan the assets of a milestone.
argument-hint: "<art|audio|all> [milestone or system]"
---

# /asset-list

Run in the main session (producer). Follow the studio protocol (`studio-protocol` skill).

## 1. Inputs

- Art: `Studio/Art/art-bible.md` approved; audio: `Studio/Audio/audio-bible.md`. Missing → offer
  `/art-bible` / `/audio-bible` first (placeholder-only lists are possible without a bible: say so).
- Sources: GDD content list and feedback section, `ux.md` screens, level documents, backlog tasks that
  need assets.
- Existing lists: new entries get the next free ID; approved entries are not changed.

## 2. Draft (no files, in parallel)

- `art-director` (art/all): entries in the template format (`.claude/gamestudiokit/templates/asset-list.md`)
  — spec, final path per the bible's Technical section, provider per
  `.claude/gamestudiokit/providers/index.md`, full prompt, acceptance, priority, owner specialist.
- `audio-director` (audio/all): the same for SFX, music and voice.

Each also returns: count per provider and an **estimated cost** for the paid ones (rough, from the provider
files), and what can start as `local` placeholders.

## 3. Decide

Present: counts per category, Must vs Should/Could, provider split, estimated cost, placeholders-first
option. Ask with AskUserQuestion: approve / change scope / placeholders now, real assets later.

## 4. Write

Delegate the writes to the directors — `Studio/Art/asset-list.md` and/or `Studio/Audio/asset-list.md` —
with status `spec` (prompt ready) or `todo` (needs more input). Asset IDs used by backlog tasks are linked
in both directions when a task exists (producer updates the task's Notes).

## 5. Record and next step

Update `active.md`. Next step: `/generate-asset` (first batch: Must assets, or placeholders for all).
