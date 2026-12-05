"""Check a rendered reel for captions that jump while they are on screen.

edit.py writes work/<reel>_moves.json: where each caption stack was drawn on every frame. A stack may move at
once only when the picture cuts; anywhere else it should glide with the speaker. This lists every frame where
a stack moved more than LIMIT pixels without a cut, and the fastest glide per reel.

    python jumps.py              all reels with a moves file
    python jumps.py tetris       one reel
"""
import json
import sys
from pathlib import Path

WORK = Path(__file__).resolve().parent / "work"
LIMIT = 31          # px per frame at 24 fps; a walking speaker moves the type well under this


def check(name: str) -> int:
    """Print the jumps in one reel; return how many there were."""
    rows = json.loads((WORK / f"{name}_moves.json").read_text())
    bad, fastest = [], 0.0
    for (t0, s0, x0, y0, _), (t1, s1, x1, y1, cut) in zip(rows, rows[1:]):
        if s0 != s1 or cut:                 # a new stack, or the picture cut: allowed to be somewhere else
            continue
        step = ((x1 - x0) ** 2 + (y1 - y0) ** 2) ** 0.5
        fastest = max(fastest, step)
        if step > LIMIT:
            bad.append((t1, round(step)))
    print(f"{name:14s} frames {len(rows):5d}  fastest glide {fastest:5.1f} px/frame  jumps {len(bad)}  {bad[:8]}")
    return len(bad)


if __name__ == "__main__":
    names = sys.argv[1:] or sorted(p.stem[:-6] for p in WORK.glob("*_moves.json"))
    sys.exit(1 if sum(check(n) for n in names) else 0)
