#!/usr/bin/env python3
"""Minimal-lane entry for Sauvage at Home: One DIY Recipe
(u-goldbars-sauvage-at-home-one-diy-recipe-39b17a82).

Writes exactly one fixed piece of text to the file the grader reads:

    <output dir>/entry.txt

The text is a short DIY perfume formula recreating the Dior Sauvage
scent at home from its public notes — bergamot on top, Sichuan
pepper, lavender and star anise in the heart, ambroxan and vanilla
at the base — with measurable proportions, mixing order, a
maceration step, dilution to a stated final concentration, and
safety notes. It is an original inspired-by formula, not the
commercial one. The recipe is 891 characters, within the 1-1000 gate.

The output dir is ``$MAKEFUN_OUTPUT_DIR`` when that variable is set
(the local-test convention) and ``/output`` otherwise (the sandbox).
The text is a constant, so the program is deterministic by
construction: run it twice and the two outputs are byte-identical.

Standard library only; no network; the output file is deliberately
made world-readable (see ENTRY_MODE below) so the grader, which
reads it as a different user, can read it; no other permission
changes and no processing of any kind beyond writing the text.
"""

import os
import sys
from pathlib import Path

RECIPE = """Sauvage at Home: Fresh Spicy Eau de Parfum

Concentrate: bergamot essential oil 20 drops, Sichuan pepper oil 6 drops, lavender essential oil 12 drops, star anise essential oil 3 drops, ambroxan 10% dilution 10 drops, vanilla absolute 10% dilution 8 drops.

1. Add the oils to a clean 10 ml amber glass bottle in this order: bergamot first, then Sichuan pepper, lavender and star anise, then ambroxan and vanilla last. Swirl gently.
2. Macerate: cap tightly and rest the concentrate in a cool, dark place for 4 weeks, swirling once a week.
3. Dilute: add 1 ml of concentrate to 9 ml perfumer's alcohol in a 10 ml spray bottle, giving a 10% eau de parfum. Shake and rest 48 hours before wearing.
Safety: patch test a drop on your inner arm and wait 24 hours. Perfumer's alcohol is flammable: no flames, mix in a ventilated room, and store the bottle upright, cool and dark, away from children."""
MAX_CHARS = 1000  # the brief's cap for the entry text; None if it sets no cap

# The grader reads entry.txt as a different user, so the output must
# be world-readable regardless of this process's umask; set the mode
# explicitly after writing the file.
ENTRY_MODE = 0o644


def main() -> int:
    if not RECIPE.strip():
        print("entry recipe is blank or only white space", file=sys.stderr)
        return 1
    if MAX_CHARS is not None and len(RECIPE) > MAX_CHARS:
        print(f"entry recipe invalid: {len(RECIPE)} chars > cap {MAX_CHARS}",
              file=sys.stderr)
        return 1
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(RECIPE, encoding="utf-8")
    os.chmod(out_path, ENTRY_MODE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
