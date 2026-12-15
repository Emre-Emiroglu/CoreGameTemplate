# Provider: Ludo AI

Sprites, spritesheet animations, images, 3D models (rig, animation), sound effects, ambience, music and
voices. Ludo recommends its **CLI** for coding agents: results are saved to disk, Unity import files can
be written, and costs are checked before spending. The MCP server is the fallback.

## Setup (Head of Studio)

- Plan with API access (Pro or Studio); generation spends credits on every plan.
- `npm install -g @ludoai/cli`, then sign in. An agent signs in in two steps so the Head of Studio sees
  the code: `ludo login --no-wait` (prints link and code) → the Head of Studio approves in the browser →
  `ludo login --continue`. CI or headless: `LUDO_API_KEY` in the environment (never in the repository).
- Optional: `ludo skill install --project` adds Ludo's own skill to `.claude/skills`. Do **not** run
  `ludo init` without approval: it writes `.ludo.json` and a section into `AGENTS.md`.
- MCP fallback: `claude mcp add --transport http ludo https://mcp.ludo.ai/mcp` with the API key in a
  header (`--header "Authorization: ApiKey <key>"`; some Ludo pages write `Authentication:` — use the
  form Ludo's current docs give). Prefer the CLI.

## Use

- Learn exact flags with `ludo <group> <command> --help` (commands and prices come from the live API;
  `ludo agent-help` prints a one-page guide). Groups: `image`, `sprite`, `model`, `audio`, `video`, `jobs`.
- Always pass `--json`, `--out <staging folder>` and `--name <asset-id>`; nothing is ever overwritten.
- Spritesheets: `--engine unity` writes the sheet's `.png.meta` (sliced sprites) and an `.anim` clip;
  keep the PNG, `.meta` and `.anim` together.
- Cost: `--dry-run` prints the cost without running; `--max-credits <n>` refuses anything more
  expensive; `LUDO_MAX_CREDITS` caps the whole session. `ludo account` shows the balance.

```bash
ludo image create --prompt "<prompt from the asset spec>" --image-type sprite --out $S --name <id> --json --dry-run
ludo sprite animate --initial-image $S/<id>.png --motion-prompt "walk cycle" --engine unity --out $S --json
ludo model create --image $S/<id>.png --out $S --json
ludo audio sound-effect --help        # then generate with the spec's description and duration
ludo audio music --description "<mood, tempo, instruments>" --duration 30 --out $S --json
```

## Errors (exit codes)

3 key missing/rejected (ask the Head of Studio to sign in) · 5 not enough credits · 6 generation failed
(refunded) · 8 rate limited · 9 timed out (job continues: `ludo jobs wait <id>`) · 10 CLI too old
(`npm install -g @ludoai/cli`) · 11 refused by the spending guard.

## Notes

- Result URLs expire after 7 days; the saved files do not.
- 3D output is GLB: Unity needs the glTFast package (`com.unity.cloud.gltfast`) to import it — or convert
  to FBX outside Unity. Note it in the asset entry.
