# <Working title> — Art Bible

> Owner: art-director (Technical section: technical-art-lead) · Status: Draft | Approved (<date>)
> Source: `Studio/Design/concept.md` (aesthetic direction), GDD content list. Sections marked
> *(standard+)* may be omitted at `minimal` rigor.

## 1. Visual pillars
Three to five words or short phrases the art must always deliver (e.g. "chunky", "readable at a glance",
"warm"). Each with one sentence on what it rules out.

## 2. Style
2D / 3D / both (from the profile), camera and perspective, rendering style (flat, cel, painterly, low-poly,
pixel art…), level of detail, outline yes/no, lighting mood. References are for clarity only: describe
what to take from each, never copy.

## 3. Palette
| Role | Hex | Use |
|---|---|---|
| Primary | | player, key interactables |
| Secondary | | |
| Accent / reward | | coins, rewards, call to action |
| Danger | | enemies, fail states |
| Background | | |
| UI text / panels | | |
Contrast rules (gameplay elements always stand out from backgrounds; colour-blind safe danger/reward cues).

## 4. Shapes and proportions
Shape language per category (friendly round player, angular enemies…), silhouettes readable at phone
size, character proportions, scale relative to the player.

## 5. Categories
Per asset category (characters, environment, props, collectibles, UI, icons, VFX): style notes, view
angle, size on screen, do / don't. Prompts start from these notes.

## 6. Prompt kit
- **Style suffix** appended to every image/3D prompt (style, palette, lighting, background).
- **Negative prompt** (what must never appear: text, watermarks, logos, real brands, extra limbs…).
- Seeds or reference images (staging/approved paths) that anchor consistency.

## 7. UI style *(when the game has UI beyond the HUD)*
Panels, buttons, fonts (licence!), icon style, animation feel (with ux-designer's `ux.md`).

## 8. Technical (technical-art-lead)
- Folders: final locations per category (e.g. `Assets/Art/Sprites/<Area>`, `Assets/Art/Models`,
  `Assets/Art/Textures`, `Assets/Art/Materials`, `Assets/Art/Animations`, `Assets/Art/VFX`); staging is
  `Assets/_Studio/Staging/<ASSET-ID>/`.
- Naming: `<category>_<name>[_<variant>]`, lowercase with underscores, e.g. `spr_coin_gold`, `mdl_crate`.
- Sizes and budgets per category: texture max size, pixels per unit, polycount, materials per object,
  atlas groups (from `Studio/Technical/budgets.md`).
- Import presets per category (`.claude/gamestudiokit/knowledge/asset-pipeline.md`).
- Shaders and render pipeline constraints.

## 9. Do and don't *(standard+)*
Short list with examples of approved and rejected assets (paths).
