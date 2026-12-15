"""S7, Chapter 11, fig:nets-twelve. Four boxes, each made of 12 cubes with edges of 1 cm, with the lines between
the cubes drawn on the faces in view. (a) 12 by 1 by 1. (b) 6 by 2 by 1. (c) 4 by 3 by 1. (d) 3 by 2 by 2.

Method: box(), solid() and unit_grid() of s7_nets draw each box. The asserts build each box from unit cubes, check
that it has 12 of them, and count the unit squares on its outside with outside(). The counts 50, 40, 38 and 32 of
ex:nets-twelve match the formula 2 x (lw + lh + wh) of prop:nets-box-surface.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_nets import LIGHT, MID, SHADE, box, kid, outside, solid, unit_grid  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

BOXES = [(12, 1, 1), (6, 2, 1), (4, 3, 1), (3, 2, 2)]  # (long, high, deep)
WANT = [50, 40, 38, 32]
for (l, h, w), want in zip(BOXES, WANT):
    cubes = {(x, y, z) for x in range(l) for y in range(h) for z in range(w)}
    assert len(cubes) == 12
    assert outside(cubes) == 2 * (l * w + l * h + w * h) == want


@figure("s7-nets-twelve", size=(FULL, 0.95), panels=4, ratios=(12.5, 6.5, 4.5, 3.9), share=True, alt="Four boxes made of 12 small cubes: a row of 12; two rows of 6; three rows of 4; and a block 3 long, 2 high and 2 deep.")
def nets_twelve(a, b, c, d):
    for p, (l, h, w), cap in zip((a, b, c, d), BOXES, ("12 by 1 by 1", "6 by 2 by 1", "4 by 3 by 1", "3 by 2 by 2")):
        kid(p)
        v, f = box(l, h, w)
        solid(p, v, f, fills=[SHADE, SHADE, MID, MID, LIGHT, LIGHT], hidden=False)
        unit_grid(p, l, h, w)
        p.caption = cap
