#!/usr/bin/env python3
"""Sauvage at Home: One DIY Recipe.

Writes one short DIY recipe recreating the Dior Sauvage scent at home
from its public notes to entry.txt. Deterministic, stdlib only, no network.
Concentration: 15% EDP — 4.5 ml concentrate in 30 ml total.
Run: python3 main.py  (writes <output>/entry.txt, /output when present)
"""

import os

RECIPE = """Sauvage at Home - 30 ml, 15% EDP (inspired-by, not the commercial formula)

CONCENTRATE (4.5 ml / 90 drops) - add in this order:
Base: vanilla absolute 10% - 8 drops; ambroxan 10% - 12 drops.
Heart: lavender oil - 18 drops; star anise oil - 7 drops; Sichuan pepper oil - 9 drops.
Top: Calabrian bergamot oil - 36 drops.

METHOD: Add base, then heart, then top to a 30 ml amber glass bottle; swirl 30 seconds. Pour in 25.5 ml perfumer's alcohol (190-proof ethanol). Cap, shake, then macerate 4 weeks in a cool dark place, shaking once a week. Spray as is - no filtering needed.

SAFETY: Patch test first - one drop on the inner arm, wait 24 hours. Alcohol is flammable: no flame, mix by an open window. Keep out of eyes; store dark and cool, labelled, away from children and pets. Never raise the pepper or anise drops - both can irritate skin.
"""


def output_dir() -> str:
    """The grader mounts /output; fall back to ./output anywhere else."""
    for candidate in (os.environ.get("OUTPUT_DIR") or "", "/output"):
        if not candidate:
            continue
        try:
            os.makedirs(candidate, exist_ok=True)
            probe = os.path.join(candidate, ".write-test")
            with open(probe, "w", encoding="utf-8") as fh:
                fh.write("ok")
            os.remove(probe)
            return candidate
        except OSError:
            continue
    fallback = os.path.join(os.getcwd(), "output")
    os.makedirs(fallback, exist_ok=True)
    return fallback


def main() -> None:
    path = os.path.join(output_dir(), "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(RECIPE)


if __name__ == "__main__":
    main()
