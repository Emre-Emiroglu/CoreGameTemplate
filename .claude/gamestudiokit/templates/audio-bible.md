# <Working title> — Audio Bible

> Owner: audio-director · Status: Draft | Approved (<date>)
> Source: `Studio/Design/concept.md` (aesthetic direction), GDD feedback section and content list.

## 1. Audio pillars
Three to five phrases the sound must deliver (e.g. "snappy and satisfying", "cosy"), each with what it rules out.

## 2. Sound style
Realistic / stylised / chiptune / orchestral…, how "juicy" feedback sounds, how loud and busy the mix is.
Mobile reality: many players play muted — every important event also has visual and haptic feedback.

## 3. Music
Genre, mood per context (menu, gameplay, tension, win, fail), tempo ranges, instruments, loop length,
how tracks transition (cut, crossfade, stingers). References for clarity only.

## 4. SFX categories
UI (tap, confirm, back, error), gameplay (actions, hits, pickups), rewards, fail/win stingers, ambience.
Per category: character, duration range, variation count (repeated sounds need 2–4 variations or pitch
randomisation).

## 5. Voice *(when the game has voice)*
Characters, tone, languages, line format.

## 6. Prompt kit
Style words added to every audio prompt; things to avoid (vocals in music, copyrighted melodies, clipping).

## 7. Technical
- Folders: `Assets/Art/Audio/Music`, `Assets/Art/Audio/SFX/<Category>` (or the project's own); staging
  `Assets/_Studio/Staging/<ASSET-ID>/`.
- Naming: `mus_<context>`, `sfx_<category>_<name>[_<nn>]`, `vo_<character>_<line>`.
- Formats and import settings (`.claude/gamestudiokit/knowledge/asset-pipeline.md`): mono SFX, loudness
  targets, sample rate, load type and compression per category.
- Mixing: groups (Music, SFX, UI, Voice), default volumes, ducking rules; how the project's settings
  (music/sound toggles) map to them.
