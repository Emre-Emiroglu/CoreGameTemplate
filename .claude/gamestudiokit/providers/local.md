# Provider: local (placeholders)

Free, offline, deterministic placeholders made by `placeholder.py` in this folder (Python 3.8+, standard
library only). The prototype stays playable; every local asset keeps status `placeholder` until a
provider or an artist replaces it.

```bash
P=.claude/gamestudiokit/providers/local/placeholder.py
S=<unity_project>/Assets/_Studio/Staging/<ASSET-ID>
python3 $P sprite      --out $S/<name>.png --size 128 --shape star --color ffaa00
python3 $P icon        --out $S/<name>.png --size 128 --shape diamond --plate 28303aff
python3 $P spritesheet --out $S/<name>.png --size 64 --frames 8 --motion pulse   # pulse | bob | spin
python3 $P texture     --out $S/<name>.png --size 256 --pattern noise --cell 32  # noise | checker | stripes | grid
python3 $P model       --out $S/<name>.obj --primitive sphere --scale 1.0        # cube | sphere | cylinder | cone | plane
python3 $P sfx         --out $S/<name>.wav --preset coin                         # click blip coin jump hit explosion powerup fail whoosh
python3 $P music       --out $S/<name>.wav --bpm 110 --bars 8 --key A --mode minor
```

- `--seed` changes the colour/noise; the same arguments always give the same file.
- Shapes: circle, square, diamond, triangle, hexagon, star. Colours `RRGGBB` or `RRGGBBAA`.
- Each call prints one JSON line (`kind`, `files`, `params`) — copy it into the provenance record.
- Use the art bible's palette colours so placeholders already read like the game.
- On Windows use `python` instead of `python3` when that is how Python is installed.
