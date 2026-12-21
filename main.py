#!/usr/bin/env python3
"""Good Girl, Inspired: a kitchen perfumery recipe.

Writes one DIY perfume recipe (at most 1000 characters) built only
from the public notes of Carolina Herrera Good Girl: almond and
coffee on top, tuberose and jasmine sambac in the heart, tonka bean,
cacao and vanilla in the base.
"""

import os
import sys

# (ingredient, grams, role) -- 6.00 g of fragrance in 24.00 g of
# perfumer's alcohol makes a 30.00 g bottle at 20% concentration.
# The white florals lead (2.20 g of the 6.00 g concentrate), the
# sweet tonka/cacao/vanilla base anchors them (2.30 g), and the
# almond/coffee top (1.50 g) stays a bright opening, not a dessert.
INGREDIENTS = [
    ("almond fragrance oil", 0.60, "top"),
    ("coffee fragrance oil", 0.90, "top"),
    ("tuberose fragrance oil", 1.20, "heart"),
    ("jasmine sambac fragrance oil", 1.00, "heart"),
    ("tonka bean fragrance oil", 0.80, "base"),
    ("cacao fragrance oil", 0.70, "base"),
    ("vanilla fragrance oil", 0.80, "base"),
    ("perfumer's alcohol", 24.00, "carrier"),
]

RECIPE = """Good Girl, Inspired - 30 g perfume (20% fragrance)
Use cosmetic-grade fragrance oils, never food extracts.
Top: almond 0.60 g, coffee 0.90 g. Heart: tuberose 1.20 g,
jasmine sambac 1.00 g. Base: tonka bean 0.80 g, cacao 0.70 g,
vanilla 0.80 g. Perfumer's alcohol 24.00 g.
On a 0.01 g scale, wearing gloves, weigh base, then heart, then
top notes into a clean glass bottle. Swirl, add the alcohol,
cap and shake 30 seconds. Label with the date; alcohol is
flammable, so keep it away from flames.
Macerate and cure 4 weeks in a cool dark cupboard, shaking
daily in week 1, then weekly. Rest 48 hours, filter through a
coffee filter if cloudy, then decant into a spray bottle.
Patch test first: one spray on the inner elbow, wait 24-48
hours, stop if it itches or reddens. Almond and tonka can
sensitise skin, so never exceed each supplier's stated maximum
use rate; keep off broken skin and away from eyes."""


def main() -> int:
    total = round(sum(grams for _, grams, _ in INGREDIENTS), 2)
    assert total == 30.00, total
    assert len(RECIPE) <= 1000, len(RECIPE)
    for note in ("almond", "coffee", "tuberose", "jasmine sambac",
                 "tonka bean", "cacao", "vanilla"):
        assert note in RECIPE.lower(), note
    target_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(target_dir, exist_ok=True)
    target = os.path.join(target_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(RECIPE + "\n")
    print(f"wrote {target} ({len(RECIPE)} characters, {total:.2f} g)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
