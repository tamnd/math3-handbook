"""F12, Chapter 2, fig:meso-plimpton-triangles. The fifteen right triangles of Plimpton 322, each scaled to the long
side l = 1, drawn with a common vertex: the diagonal of row n ends at (1, b/l). The numbers x of the rows are those
of Robson (2001), Table 4; the triangle of x has b/l = (x - 1/x)/2 and d/l = (x + 1/x)/2. The program checks that
the angles fall from row to row, from 44.76 to 31.89 degrees, and that all lie below 45 degrees."""
import math
import os
import sys
from fractions import Fraction

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import figure, style  # noqa: E402

XS = ["2;24", "2;22 13 20", "2;20 37 30", "2;18 53 20", "2;15", "2;13 20", "2;09 36", "2;08", "2;05", "2;01 30",
      "2", "1;55 12", "1;52 30", "1;51 06 40", "1;48"]


def parse(s):
    whole, _, frac = s.partition(";")
    r, scale = Fraction(int(whole)), Fraction(1)
    for f in frac.split():
        scale /= 60
        r += scale * int(f)
    return r


RATIO = []
for s in XS:
    x = parse(s)
    bl, dl = (x - 1 / x) / 2, (x + 1 / x) / 2
    assert dl * dl - bl * bl == 1
    RATIO.append(float(bl))
ANG = [math.degrees(math.atan(r)) for r in RATIO]
assert all(a > b for a, b in zip(ANG, ANG[1:]))
assert round(ANG[0], 2) == 44.76 and round(ANG[-1], 2) == 31.89 and ANG[0] < 45

ALT = ("Fifteen right triangles with a common vertex at the lower left and a common horizontal long side of length "
       "1. Their diagonals form a fan of fifteen lines that end on a vertical line at distance 1, at heights from "
       "about 0.99 for row 1 down to about 0.62 for row 15. A dashed line at 45 degrees lies above all of them. "
       "Rows 1, 11 and 15 are labelled with their angles 44.76, 36.87 and 31.89 degrees.")


@figure("f12-meso-plimpton-triangles", size=(3.2, 2.6), aspect="equal", alt=ALT)
def draw(c):
    c.segment((0, 0), (1, 1), color="muted", width=style.CONSTR, dash="dashed")
    c.label((0.45, 0.45), r"45^\circ", pos="above left", color="muted", size="footnotesize")
    c.segment((0, 0), (1, 0), color="ink", width=style.CURVE)
    c.segment((1, 0), (1, RATIO[0]), color="ink", width=style.VECTOR)
    c.right_angle((1, 0), (0, 0), (1, 1))
    for n, r in enumerate(RATIO, 1):
        strong = n in (1, 11, 15)
        c.segment((0, 0), (1, r), color="accent" if strong else "ink",
                  width=style.VECTOR if strong else style.CONSTR)
    for n in (1, 11, 15):
        r = RATIO[n - 1]
        c.text((1, r), f"row {n}, {ANG[n - 1]:.2f}°", pos="right", color="accent", size="footnotesize")
    c.label((0.5, 0), "l = 1", pos="below", size="footnotesize")
