"""D1, Chapter 14, fig:k5-no-triangle. The pentagon and the pentagram: a coloring of K5 with no monochromatic triangle.

The vertices 0, ..., 4 sit on a circle. The edge {i, j} is red (solid) when j - i = +-1 mod 5, and blue (dashed)
when j - i = +-2 mod 5. (a) The red edges, (b) the blue edges, (c) both. The method: the program checks that each
color class is a single 5-cycle and that no triangle of K5 is monochromatic.
"""

import math
from itertools import combinations

from mhb.figlib import FULL, figure

RED, BLUE = "series5", "series1"
POS = {i: (math.cos(math.radians(90 + 72 * i)), math.sin(math.radians(90 + 72 * i))) for i in range(5)}


def color(i, j):
    return "red" if (j - i) % 5 in (1, 4) else "blue"


EDGES = list(combinations(range(5), 2))
for col in ("red", "blue"):
    deg = [sum(1 for e in EDGES if v in e and color(*e) == col) for v in range(5)]
    assert deg == [2] * 5, (col, deg)
assert not [t for t in combinations(range(5), 3) if len({color(u, w) for u, w in combinations(t, 2)}) == 1]

ALT = ("Three drawings of five points on a circle, numbered 0 to 4. (a) The five red solid edges of the pentagon. "
       "(b) The five blue dashed edges of the five-pointed star. (c) All ten edges together.")


@figure("d1-k5-no-triangle", size=(FULL, 1.95), panels=3, alt=ALT)
def k5(a, b, c):
    for cv, which in ((a, {"red"}), (b, {"blue"}), (c, {"red", "blue"})):
        for i, j in EDGES:
            col = color(i, j)
            if col in which:
                cv.segment(POS[i], POS[j], color=RED if col == "red" else BLUE, width=1.0,
                           dash="solid" if col == "red" else "dashed")
        for i, p in POS.items():
            cv.point(p, r=2.2)
            cv.label(p, str(i), pos=90 + 72 * i, size="small")
    a.caption = "red: the pentagon"
    b.caption = "blue: the pentagram"
    c.caption = "both"
