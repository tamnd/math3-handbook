"""F8 Chapter 4, fig:qelm-existential. The order [0, 1] u [2, 3] and a larger order that solves three formulas.

The program checks the three formulas: between 1 and 2, before 0 and after 3 there is no point of the small order, and
the larger order has one point in each of the three places.
"""

from fractions import Fraction

from mhb.figlib import FULL, figure

SMALL = [Fraction(k, 20) for k in range(0, 61) if k <= 20 or k >= 40]
NEW = [Fraction(-3, 5), Fraction(3, 2), Fraction(18, 5)]
TESTS = [lambda y: y < 0, lambda y: 1 < y < 2, lambda y: 3 < y]
assert not any(t(y) for t in TESTS for y in SMALL)
assert all(sum(t(y) for y in NEW) == 1 and t(p) for t, p in zip(TESTS, NEW))

ALT = ("Above, two segments from 0 to 1 and from 2 to 3 with a gap between them. Below, the same two segments and "
       "three new points: one before 0, the point c in the gap, and one after 3. Between the rows stand the "
       "formulas: there is a y below 0, there is a y between 1 and 2, there is a y above 3. Dashed lines lead from "
       "them to the new points.")


@figure("f8-qelm-existential", size=(FULL * 0.95, 2.0), alt=ALT)
def existential(c):
    s, top, mid, low = 2.0, 1.9, 1.0, 0.0
    for y in (top, low):
        for a, b in ((0, 1), (2, 3)):
            c.segment((a * s, y), (b * s, y), width=1.6)
            for v in (a, b):
                c.point((v * s, y), r=2.4)
                c.label((v * s, y), str(v), pos="above" if y == top else "below", size="small", gap=5)
    words = [r"\exists y \, (y < 0)", r"\exists y \, (1 < y \wedge y < 2)", r"\exists y \, (3 < y)"]
    for p, w in zip(NEW, words):
        x = float(p) * s
        c.label((x, mid), w, pos="center", size="small", color="accent")
        c.segment((x, mid - 0.22), (x, low + 0.12), color="muted", width=0.5, dash="dashed")
        c.point((x, low), r=2.6, color="accent")
    c.label((float(NEW[1]) * s, low), "c", pos="below", size="small", gap=5, color="accent")
