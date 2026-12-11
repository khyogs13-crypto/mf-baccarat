#!/usr/bin/env python3
"""Baccarat Rouge 540: Write the Home Recipe.

Writes one original DIY inspired-by recipe to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt). Deterministic: same output on every run.
Python 3.13, standard library only.
"""

import os
from pathlib import Path

RECIPE = """Baccarat Rouge 540 - Home Recipe (inspired-by blend, makes 10 ml)

You need: perfumer's alcohol, a 10 ml dark glass bottle, a pipette. From a DIY perfumery supplier: saffron and jasmine absolute, amberwood, ambroxan, cedarwood, fir balsam, oakmoss absolute, ethyl maltol (sugar-cane sweetness), ambrette seed (ambergris stand-in).

Blend, in drops: saffron 3, jasmine 5, amberwood 6, ambrette seed 4, fir balsam 4, cedarwood 5, ambroxan 10% 3, oakmoss 2, ethyl maltol 10% 2. Swirl gently.

Top up with perfumer's alcohol to 10 ml (about 20% concentrate). Cap, date it, macerate 4 weeks in a cool dark place, shaking daily in week one, then weekly. The amberwood-ambergris heart and balsamic base deepen over the month.

Wear: 1-2 sprays on wrists and neck - strong, a little goes far. Skin-test one drop on your inner arm, wait 24 hours. Store in dark glass away from heat and light; keeps 6-12 months. Original inspired-by blend from the published notes, not the commercial formula.
"""


def main() -> int:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    text = RECIPE.strip() + "\n"
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
