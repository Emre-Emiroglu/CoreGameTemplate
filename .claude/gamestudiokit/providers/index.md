# Asset-generation providers

Read by `/generate-asset` and the art and audio agents. One file per provider describes setup, commands,
costs and output. **Setup is the Head of Studio's**: agents never sign in, buy credits or store keys; keys
and OAuth tokens never go into the repository (`.mcp.json` holds server URLs only).

## Capabilities

| Asset kind | unity-ai | ludo | meshy | elevenlabs | local |
|---|---|---|---|---|---|
| Sprite, icon, UI image | ✓ sprite | ✓ | ✓ text_to_image | – | ✓ placeholder |
| Sprite animation (spritesheet) | – | ✓ (+ Unity `.meta`/`.anim`) | – | – | ✓ simple |
| Texture, material | ✓ | ✓ image | ✓ texture_model | – | ✓ tileable |
| 3D model | – | ✓ GLB | ✓ GLB/FBX | – | ✓ primitives (OBJ) |
| Rig, 3D animation | ✓ humanoid animation | ✓ | ✓ rig/animate | – | – |
| Sound effect | ✓ | ✓ | – | ✓ | ✓ presets |
| Music | – | ✓ | – | ✓ | ✓ simple loop |
| Voice | – | ✓ | – | ✓ | – |

## Choosing a provider

1. The asset entry's `Provider` field, if the art/audio lead set one.
2. Otherwise the first provider in `generation.providers` (Head of Studio profile) that supports the kind
   **and is set up** (check: `ludo account` / the MCP server listed by `claude mcp list` or `/mcp`).
3. Otherwise `local` — always available, free, placeholders only (status `placeholder`, not `final`).

## Paid calls

- Every paid generation is part of a **batch** shown to the Head of Studio first: asset IDs, provider,
  operation, estimated credits (Ludo `--dry-run`, Meshy `get_balance` price list, ElevenLabs credit
  estimate), and the session total against `generation.budget_per_session`. One approval runs the batch.
- `generation.paid_approval`: `batch` (default) / `every-call` / `within-budget` (no question while the
  session total stays inside the budget). A batch that would pass the budget stops and asks.
- Never retry a paid call blindly: failed jobs are reported; Meshy create calls reuse the same
  `request_id` when retried so they are not charged twice.

## Output and provenance

- Files go to the staging folder `<unity_project>/Assets/_Studio/Staging/<ASSET-ID>/` — never straight
  into the game's folders. `/asset-review` promotes approved files.
- Record provenance in the asset's entry in `Studio/Art/asset-list.md` or `Studio/Audio/asset-list.md`:
  provider, model/operation, prompt and parameters (seed), job/task id, credits, date, files, licence note
  (commercial use depends on the provider plan — the Head of Studio confirms it once per provider).
