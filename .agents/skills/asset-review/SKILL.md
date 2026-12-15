---
name: asset-review
description: Asset review workflow of the GameStudioKit studio — the Head of Studio reviews staged assets (with the art/audio director's recommendation and technical-art-lead's validation), then approved assets are promoted from Assets/_Studio/Staging/<ID>/ to their final folders with their .meta files and import settings, and the asset list records the decision; rejected ones are regenerated or cut. Use after /generate-asset, when the user wants to approve, reject or regenerate generated assets, or to clean up staging.
argument-hint: "[asset IDs | all-staged]"
---

# /asset-review

Run in the main session (producer). Follow the studio protocol (`studio-protocol` skill). Only the Head
of Studio approves an asset.

## 1. Collect

Staged entries (status `staged` or `placeholder` awaiting a decision) from both asset lists, or the IDs
given. For each: staging files, spec and acceptance, provenance (credits), the director's recommendation,
validation verdict. Missing recommendation/validation → get them first (as in `/generate-asset` step 5).

## 2. Show

The Head of Studio looks in the Editor (staging folder `Assets/_Studio/Staging/`). Offer to open files when
possible (e.g. `ludo preview`, the OS viewer) — never claim you have seen an image or heard a sound you
could not inspect; you can read image dimensions and audio lengths.

## 3. Decide

Ask with AskUserQuestion (one question per asset, up to four per call; variants as options):
**Approve** (variant) / **Regenerate** (with a note → back to `/generate-asset`) / **Keep as placeholder**
/ **Reject** (cut). Record each answer in the entry's Review line with the date.

## 4. Promote approved assets

Delegate to `technical-art-lead` with Write = the approved assets' staging folders and final paths:
move files **with their `.meta`** (or `AssetDatabase.MoveAsset` through the Unity CLI when an Editor is
connected), rename to the final names, apply import settings, assign atlases/mixer groups, delete the
emptied staging folder (with its `.meta`). Placeholders that stay in use are promoted the same way, with
status `placeholder`; a later approved replacement overwrites the file **in place** (same path and `.meta`)
so references survive.

## 5. Close

Status `approved` / `placeholder` / `rejected` / `cut` in the asset lists; tasks waiting for these assets
are told in the backlog (Notes). Report what moved where and the editor steps left (assign sprites to
prefabs, fill sound dictionaries…) — those are engineering tasks or Head of Studio steps. Update `active.md`.
