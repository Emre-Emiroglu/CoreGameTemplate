---
paths:
  - "**/*.shader"
  - "**/*.hlsl"
  - "**/*.cginc"
  - "**/*.shadergraph"
  - "**/*.compute"
---

# Shaders (GameStudioKit)

- Match the project's render pipeline (URP by default); keep custom shaders SRP Batcher compatible
  (material properties in `CBUFFER_START(UnityPerMaterial)`).
- Mobile first: half precision where it is enough, few texture samples, little alpha test and overdraw,
  `shader_feature_local` over `multi_compile` to limit variants.
- Follow the art bible's technical section and `.claude/gamestudiokit/knowledge/asset-pipeline.md`.
