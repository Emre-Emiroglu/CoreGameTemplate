# GPU, UI and mobile optimisation

Distilled from the Head of Studio's notes and optimisation sessions.

## Terms
- **Draw call** — CPU asks the GPU to draw something with given mesh, material, shader, transform. Costly
  on the CPU side. Roughly *meshes × materials* per object.
- **SetPass call** — a change of GPU render state (shader/material pass). Many materials → many SetPass calls.
- **Batch** — several objects drawn with one call. Unity's Stats window shows *Batches*, not draw calls.
- Triangles/vertices, shadow casters (every shadow caster adds draws), overdraw (transparent layers).

## Tools
- **Frame Debugger** — step through a frame's draw order; see why batches break.
- **Profiler → Rendering** — batches, SetPass calls, triangles, vertices, used textures and render
  textures (count and size), buffers.
- **Profiler → UI / UI Details** — canvas rebuilds, layout cost, batches, markers for interactions.

## Techniques, in Unity's recommended priority
1. **SRP Batcher** (URP/HDRP, on by default): batches objects sharing a *shader variant* even with
   different materials; covers skinned meshes. Overrides GPU instancing.
2. **Static batching**: objects that never move, same material → mark static. Saves CPU (no transform
   updates) and GPU draws, including shadows.
3. **GPU instancing**: many copies of the same mesh + material (foliage, crowds, props that move a little).
4. **Dynamic batching**: small moving meshes (vertex limits: ~300 vertices, fewer attributes); has CPU cost.

Plus:
- **Materials/shaders**: fewer materials; simple shaders on mobile (avoid the full standard/lit shader
  when an unlit or simple lit one gives the look); avoid many shader variants.
- **Textures**: right size, platform compression (ASTC/ETC2), mipmaps for 3D only, atlases (sprite atlas
  for 2D/UI) so many objects share one material.
- **Meshes**: combine child meshes the artist split; low vertex counts on mobile; LODs for 3D.
- **Shadows**: fewer casters, lower resolution, fewer cascades, distance limits; bake where possible.
- **Read/Write Enabled** off for meshes and textures unless modified at runtime (otherwise kept in CPU
  and GPU memory).
- **Camera**: far clip as short as the game allows.

## UI checklist (uGUI)
- [ ] Split canvases by update frequency: any change rebuilds its whole canvas.
- [ ] Hide with `CanvasGroup.alpha` / disabling the canvas, not by rebuilding layouts.
- [ ] Avoid Layout Groups on frequently changing content; avoid nested layout groups.
- [ ] No Animator on UI elements (dirties every frame) — tween with PrimeTween or similar.
- [ ] Sprite atlases for UI; few materials.
- [ ] `Raycast Target` off on everything that is not interactive.
- [ ] Best Fit and Rich Text off unless needed; avoid Outline/Shadow components.
- [ ] World Space / Screen Space–Camera canvases have their camera assigned (otherwise searched every frame).

## Mobile checklist
- [ ] Target frame rate set explicitly (30 for most casual games, 60 when the game needs it); match
      animation sample rates.
- [ ] Low vertex counts, few materials, atlases, compressed textures and audio.
- [ ] Thermal and battery: avoid needless every-frame work; consider Adaptive Performance to react to
      thermal state and keep a stable frame rate.
- [ ] Short camera far clip; few real-time lights and shadows.
- [ ] Test on the low-end target device from `Studio/Technical/budgets.md`.
