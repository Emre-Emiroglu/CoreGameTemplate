---
name: generate-asset
description: Asset generation workflow of the GameStudioKit studio — plans a batch of asset-list entries (ART/SFX/MUS/VO IDs), picks providers (Ludo AI CLI, Meshy hosted MCP, ElevenLabs hosted MCP, Unity AI hand-off, free local placeholders), shows the estimated credits against the session budget for one Head of Studio approval, has the artists and audio specialists generate into Assets/_Studio/Staging/<ID>/, validates import settings and records provenance. Use to generate or regenerate sprites, icons, textures, 3D models, animations, sound effects, music or voice, or to make placeholders for a prototype.
argument-hint: "[asset IDs | 'next' | 'placeholders' ] [--provider <name>]"
---

# /generate-asset

Run in the main session (producer). Follow the studio protocol (`studio-protocol` skill). Provider
details: `.claude/gamestudiokit/providers/index.md` and one file per provider.

## 1. Select the batch

- Asset IDs from the argument; `next` = Must entries with status `spec`; `placeholders` = every `spec`/`todo`
  entry without an approved asset, generated with `local`.
- Read each entry (Grep its heading in `Studio/Art/asset-list.md` / `Studio/Audio/asset-list.md`). An
  entry without a complete spec and prompt → route it to its director first.
- Keep batches small (≈ 3–10 assets) so review stays easy.

## 2. Providers and setup

For each asset: the entry's provider, else the profile's order (`generation.providers`) filtered by
capability, else `local`. Check the provider is set up **without spending**:
- `ludo`: `ludo account --json` (signed in, credits).
- `meshy`, `elevenlabs`: the MCP server is connected (`claude mcp list` or `/mcp`); Meshy `get_balance`.
- `unity-ai`: the Head of Studio will generate in the Editor (hand-off card).
Not set up → show the setup steps from the provider file and offer `local` placeholders instead.

## 3. Cost and approval

Estimate per asset: Ludo `--dry-run`, Meshy `get_balance` prices, ElevenLabs from the plan's rates;
`local` is free. Show a table — ID, asset, provider, operation, variations, estimated credits — and the
session total against `generation.budget_per_session` (per provider).

`generation.paid_approval` (default `batch`; an older profile's `ask_before_paid_call: true` means `batch`):
- `batch` → ask once with AskUserQuestion: run the batch / change it / only placeholders.
- `every-call` → the batch is approved as a plan, and each paid call is confirmed before it runs (the
  main session runs those calls itself or delegates one asset per brief).
- `within-budget` → run without asking while the session total stays within the budget.
Exceeding the budget always stops and asks. Free `local` batches still follow `approvals.code_and_assets`.

## 4. Generate (parallel by specialist)

Delegate per owner (`2d-artist`, `3d-artist`, `animator`, `vfx-artist`, `sound-designer`, `composer`), one
brief each, **in parallel**: asset IDs, provider and operation, approved credit cap, Write =
`<unity_project>/Assets/_Studio/Staging/<ID>/` for each ID and those entries' status/provenance lines in
the asset list. Unity AI assets: write the hand-off cards, then ask the Head of Studio to generate and tell
you when the files are in staging.

## 5. Validate

Delegate to `technical-art-lead` (art and audio imports): the asset-pipeline checklist on the staged files
(sizes, budgets, import settings, transparency, loops) — fixes to import settings only, inside staging;
verdict VALID / FIX per asset. Then the owning director's quick style check (APPROVE / REGENERATE /
REJECT recommendation). Nothing is promoted here.

## 6. Report

In the Head of Studio's language: per asset — files, provider, credits spent, validation, director's
recommendation; session total spent vs budget. Next step: `/asset-review` (open the staging folder in the
Editor to look and listen first). Update `active.md`.
