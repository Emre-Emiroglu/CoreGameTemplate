---
paths:
  - "**/Assets/_Studio/Staging/**"
  - "Studio/Art/asset-list.md"
  - "Studio/Audio/asset-list.md"
---

# Generated assets (GameStudioKit)

- Generated files live in `Assets/_Studio/Staging/<ASSET-ID>/` until the Head of Studio approves them in `/asset-review`.
  Nothing in scenes, prefabs or code references a staging file.
- Paid generation runs only inside a batch the Head of Studio approved (`/generate-asset`), within its credit cap.
- Every generation gets a provenance line in its asset-list entry (provider, operation/model, prompt, seed,
  job id, credits, date, files, licence note).
- Move assets with their `.meta` files; never regenerate GUIDs or delete an asset that is referenced.
- Prompts never name living artists, franchises, brands, trademarks or real games' characters.
