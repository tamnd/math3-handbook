"""A7, Chapter 5, fig:intx-quadratic. The rings of integers of Q(sqrt d) for d = -1, -3, -5 and 2.

By prop:intx-quadratic the ring is Z[sqrt d] for d = 2, 3 mod 4 and Z[(1 + sqrt d)/2] for d = 1 mod 4. For d < 0 the
point x + y sqrt d is drawn in the complex plane; for d = 2 the point a + b sqrt 2 is drawn at (a, b). For d = -3 the
hollow points are the integers outside Z[sqrt(-3)]. The program checks the case split, and that every drawn point has
integral trace and norm, while the hollow points are not in Z[sqrt(-3)].
"""

import math
from fractions import Fraction as F

from mhb.figlib import WIDE, figure

DS = [-1, -3, -5, 2]
assert [d % 4 for d in DS] == [3, 1, 3, 2]   # only d = -3 needs the halves


def elements(d, n=4):
    """Coordinates (r, s) of r + s sqrt d in the ring of integers, with |r|, |s| small."""
    half = d % 4 == 1
    out = []
    for a in range(-n, n + 1):
        for b in range(-n, n + 1):
            r, s = (F(a) + F(b, 2), F(b, 2)) if half else (F(a), F(b))
            out.append((r, s))
    return out


for d in DS:
    for r, s in elements(d):
        assert (2 * r).denominator == 1 and (r * r - d * s * s).denominator == 1   # trace and norm in Z
assert any(s.denominator == 2 for r, s in elements(-3))

ALT = ("Four panels of dots. Z[i]: a square grid. Z[omega]: a triangular grid, with every other row hollow. "
       "Z[sqrt(-5)]: rows of unit spacing, far apart vertically. Z[sqrt 2]: a square grid of the coefficient pairs.")

COL = "accent"
NAMES = [r"\mathbb{Z}[i]", r"\mathbb{Z}[\omega]", r"\mathbb{Z}[\sqrt{-5}]", r"\mathbb{Z}[\sqrt 2]"]
XM, YM = 1.3, 2.4


@figure("a7-intx-quadratic", size=(WIDE * 1.15, 1.9), panels=4, alt=ALT)
def quadratic(*cs):
    for c, d, name in zip(cs, DS, NAMES):
        c.segment((-XM - 0.1, 0), (XM + 0.1, 0), color="muted", width=0.4)
        c.segment((0, -YM - 0.1), (0, YM + 0.1), color="muted", width=0.4)
        for r, s in elements(d):
            x = float(r)
            y = float(s) * (math.sqrt(-d) if d < 0 else 1.0)
            if abs(x) <= XM + 1e-9 and abs(y) <= YM + 1e-9:
                c.point((x, y), color=COL, hollow=s.denominator == 2, r=1.6)
        c.label((0, -YM - 0.2), name, pos="below", size="footnotesize")
