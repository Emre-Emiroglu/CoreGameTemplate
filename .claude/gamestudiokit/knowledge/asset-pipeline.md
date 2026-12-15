# Asset pipeline and import settings (mobile)

Defaults for the Technical Art department. Budgets in `Studio/Technical/budgets.md` override them.

## Folders and naming
- Generated files land in `Assets/_Studio/Staging/<ASSET-ID>/` and are promoted to their final folder
  only after review. Nothing in the game references a staging file.
- Move an asset **with its `.meta`** (or with `AssetDatabase.MoveAsset` in the Editor) so its GUID and
  every reference survive. Never delete and re-import an asset that is already referenced.
- Lowercase names with a category prefix: `spr_`, `ui_`, `ico_`, `tex_`, `mat_`, `mdl_`, `anim_`, `vfx_`,
  `sh_`, `mus_`, `sfx_`, `vo_`.

## Sprites and UI
- Texture Type *Sprite (2D and UI)*, Mesh Type *Tight* for gameplay sprites, *Full Rect* for UI/9-slices.
- One **pixels per unit** value for the whole game (art bible); pivot set on purpose (feet for
  characters, centre for pickups).
- Pack sprites that are drawn together into **Sprite Atlases** (per screen or per gameplay context).
- Max size just above the largest on-screen size; no mipmaps for UI and 2D; Read/Write off.
- Pixel art: Filter *Point*, Compression *None* or high quality, no mipmaps.

## Textures (3D)
- Power-of-two sizes; mipmaps on; max size per category (e.g. props 512, hero 1024).
- Compression: **ASTC** (Android and iOS; 6×6 default, 4×4 for detailed/UI, 8×8 for large backgrounds);
  ETC2 fallback for very old Android only.
- Normal maps as *Normal map* type; masks packed into channels; sRGB off for data textures.
- Read/Write off unless modified at runtime.

## Models
- FBX imports natively; GLB/glTF needs the glTFast package (`com.unity.cloud.gltfast`).
- Scale factor so 1 unit = 1 metre; pivot at the base; Y up.
- Read/Write off; mesh compression low/medium for static props; *Optimize Mesh* on; generate lightmap UVs
  only for lightmapped statics.
- Polycount and material count per category from the budgets; combine meshes the artist split for no
  reason; LODs for 3D objects that appear large and far.
- Rigs: *Humanoid* for retargetable characters (Mixamo/Unity humanoid skeletons), *Generic* otherwise;
  animation compression *Optimal*; remove unused curves.

## Materials and shaders
- Few shared materials; one shader per look; URP *Simple Lit* or *Unlit* on mobile unless the art needs Lit.
- SRP Batcher compatibility for custom shaders; GPU instancing for many copies of one mesh.

## Audio
| Category | Channels | Load type | Compression | Notes |
|---|---|---|---|---|
| Short SFX (< 1 s), frequent | Mono | Decompress on Load | ADPCM | low CPU, fast start |
| Other SFX | Mono | Compressed in Memory | Vorbis ~70% | |
| Music, ambience | Stereo (mono if small) | Streaming | Vorbis ~50–70% | one stream at a time |
| Voice | Mono | Compressed in Memory / Streaming | Vorbis | |
- Sample rate: *Optimize Sample Rate* or 22–44.1 kHz; *Force To Mono* for SFX; *Preload Audio Data* on
  for SFX, off for streams.
- Loudness consistent across clips (normalise before import); no clipping; trim silence; music loops
  cut on the beat.

## Animation (2D)
- Spritesheets sliced in the Sprite Editor (or by Ludo's generated `.meta`); clips at the game's frame
  rate (12–24 fps for 2D); Animator only where state machines are needed, tweens for simple motion.

## Validation checklist (technical-art-lead)
- [ ] Right folder and name; staging files not referenced.
- [ ] Import settings match the category; sizes/polycount inside budget.
- [ ] Transparent where it should be; no seams on tileables; loops loop.
- [ ] Atlas group assigned; material shared where possible.
- [ ] Provenance recorded; licence note present.
