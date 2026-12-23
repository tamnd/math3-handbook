"""D7, Chapter 4, fig:szrl-energy. The energy of a block as an area: bars with the width of the weight and the height of
the square of the density, before a split and after two different splits with the same mean density 1/2.

The program checks the mean densities and the three areas 0.25, 0.30 and 0.50.
"""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from szrlkit import letters, rect  # noqa: E402

from mhb.figlib import FULL, figure, style  # noqa: E402

SPLITS = [([0.5], 0.25), ([0.8, 0.6, 0.4, 0.2], 0.30), ([1.0, 1.0, 0.0, 0.0], 0.50)]
for ds, area in SPLITS:
    assert math.isclose(sum(ds) / len(ds), 0.5) and math.isclose(sum(d * d for d in ds) / len(ds), area)

ALT = ("Three plots over the interval from 0 to 1, with heights from 0 to 1. Left: one bar of height one quarter over the "
       "whole interval. Middle: four bars of equal width with the heights 0.64, 0.36, 0.16 and 0.04. Right: two bars "
       "of height 1 over the left half and nothing over the right half. A dashed line has the height one quarter.")


@figure("d7-szrl-energy", size=(FULL, 2.1), panels=3, alt=ALT)
def draw(*cs):
    for c, (ds, _) in zip(cs, SPLITS):
        w = 1 / len(ds)
        for i, d in enumerate(ds):
            if d:
                c.region(rect(i * w, (i + 1) * w, 0, d * d), k=style.REGION_STRONG, edge="accent")
            c.label(((i + 0.5) * w, 0), f"{d:g}", pos="below", size="footnotesize")
        c.segment((0, 0), (1, 0), width=style.AXIS)
        c.segment((0, 0), (0, 1), width=style.AXIS)
        for y, t in ((0.25, "0.25"), (1, "1")):
            c.tick((0, y), (1, 0))
            c.label((0, y), t, pos="left", size="footnotesize")
        c.segment((0, 0.25), (1, 0.25), color="ink", width=style.CTRL, dash="dashed")
    letters(cs, 0.5, -0.32)
