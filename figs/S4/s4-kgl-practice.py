"""S4, Chapter 10, fig:kgl-practice. Three things to read for the exercises. (a) A pencil over a ruler, from 0 to
57 mm. (b) A kitchen scale from 0 to 1000 g with a tick at each 50 g; the pointer shows 350 g. (c) A jug of 500 mL with
a mark at each 50 mL; the water is at 250 mL.

Method: the ruler, the dial and the jug come from s4kit_kgl and are drawn from millimetres, grams and millilitres; the
code checks that each reading falls on a tick.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s4kit_kgl import FILL, dial, jug, rect, ruler  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402
from mhb.figlib.school import kid  # noqa: E402

PENCIL, MASS, WATER = 57, 350, 250
assert MASS % 50 == 0 and WATER % 50 == 0


@figure("s4-kgl-practice", size=(FULL, 2.2), panels=3, ratios=(1.35, 1, 0.8), share=False, alt="Three pictures to read: a pencil over a ruler from 0 to 7 centimetres; a kitchen scale from 0 to 1000 grams with a mark every 50 grams; a jug of 500 millilitres with a mark every 50 millilitres.")
def practice(a, b, c):
    for k in (a, b, c):
        kid(k, "normalsize")
    X = ruler(a, 0, 7, u=0.6, at=(0.0, 0.0), h=0.95, size="footnotesize")
    y = 0.3
    rect(a, X(0), y, X(PENCIL) - 0.35, y + 0.28, fill=FILL)
    a.polygon([(X(PENCIL) - 0.35, y), (X(PENCIL), y + 0.14), (X(PENCIL) - 0.35, y + 0.28)], color="ink", width=0.8,
              fill="white")
    for mm in (0, PENCIL):
        a.segment((X(mm), y), (X(mm), 0.0), color="muted", width=0.5, dash="dashed")
    a.caption = "a pencil"
    dial(b, 1000, 50, 200, MASS, R=1.3, size="scriptsize")
    b.text((0.0, 0.4), "g", size="footnotesize")
    b.caption = "a scale"
    jug(c, 500, 50, 100, WATER, w=1.0, h=2.4, size="footnotesize")
    c.caption = "a jug"
