---
name: art-bible
description: Art direction workflow of the GameStudioKit studio — the art-director writes the art bible (visual pillars, style, palette, shapes, categories, prompt kit) and the technical-art-lead its technical section (folders, naming, sizes, budgets, import presets), with style choices and optional look tests decided by the Head of Studio, in Studio/Art/art-bible.md. Use after the concept or GDD to define how the game looks, to change the art style, or before generating art assets.
argument-hint: "[change to make]"
---

# /art-bible

Run in the main session (producer). Follow the studio protocol (`studio-protocol` skill).

## 1. Inputs

- `Studio/Design/concept.md` (aesthetic direction) must exist; the GDD content list and `ux.md` help.
- Profile: `art_style`, platforms, `generation.providers`.
- Existing `Studio/Art/art-bible.md` → this is a change: go to section 5.
- `art-director` or `technical-art-lead` missing → protocol "Missing agents".

## 2. Directions (no files)

Delegate to `art-director`: two or three distinct visual directions, each with pillars, style, a palette
(hex), shape language, references described in words, and its cost/risk for generation (how well the
providers in the profile can hold it consistently). In parallel, `technical-art-lead`: budgets per
category for the target devices and the render pipeline's constraints (no files).

## 3. Decide

Present the directions in the Head of Studio's language. Ask with AskUserQuestion: pick one / combine
(via "Other") / see look tests first. **Look tests** = a small approved batch through `/generate-asset`
(e.g. one character, one prop, one background per direction; `local` placeholders are free but only show
palette and shapes) — show the cost first. Then the choice, and approval to write the bible.

## 4. Write

In sequence: `art-director` writes `Studio/Art/art-bible.md` (template
`.claude/gamestudiokit/templates/art-bible.md`) without the Technical section; then `technical-art-lead`
writes the Technical section in the same file (only that section). Look-test assets that the Head of
Studio liked become the bible's anchors (their staging paths), and get asset IDs when promoted.

## 5. Changing the bible

`art-director` proposes the change and its impact (approved assets that no longer fit — list IDs). After
approval, write it and mark affected assets for regeneration in `Studio/Art/asset-list.md`.

## 6. Record and next step

Update `active.md`. Next step: `/asset-list art` (or `/audio-bible` if audio direction is missing).
