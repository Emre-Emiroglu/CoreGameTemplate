---
name: audio-bible
description: Audio direction workflow of the GameStudioKit studio — the audio-director writes the audio bible (pillars, sound style, music per context, SFX categories, prompt kit, mixing and technical rules) in Studio/Audio/audio-bible.md, with the direction and optional sound tests decided by the Head of Studio. Use after the concept or GDD to define how the game sounds, to change the sound or music direction, or before generating audio.
argument-hint: "[change to make]"
---

# /audio-bible

Run in the main session (producer). Follow the studio protocol (`studio-protocol` skill).

## 1. Inputs

- `Studio/Design/concept.md` must exist; the GDD's feedback section and content list help.
- How the project plays audio (core-game-template: sound/music enums and settings) — the audio-director
  reads it.
- Existing `Studio/Audio/audio-bible.md` → a change: the audio-director proposes it with its impact on
  approved clips (IDs), then write after approval.
- `audio-director` missing → protocol "Missing agents".

## 2. Directions (no files)

Delegate to `audio-director`: two directions (style, music per context, SFX character, references in
words) and what the profile's providers can produce for each.

## 3. Decide

Ask with AskUserQuestion: pick / combine / hear sound tests first. **Sound tests** = a small approved batch
via `/generate-asset` (e.g. a menu loop, a reward sound, a hit sound per direction; `local` placeholders are
free but only show tempo and character) — show the cost first. Then the choice and approval to write.

## 4. Write

`audio-director` writes `Studio/Audio/audio-bible.md` (template
`.claude/gamestudiokit/templates/audio-bible.md`). Liked test clips become anchors.

## 5. Record and next step

Update `active.md`. Next step: `/asset-list audio`.
