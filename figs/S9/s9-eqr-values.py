"""S9, Chapter 2, fig:eqr-values. The values of three ratios on a number line from 0 to 1: 3 : 5 has the value 0.6,
2 : 3 and 4 : 6 have the value 2/3. Equal values sit at one point; the larger value is the stronger drink."""

from fractions import Fraction as F

from mhb.figlib import FULL, figure
from _s9 import nf

L = 9.0
PTS = [((3, 5), "below"), ((2, 3), "above"), ((4, 6), "below")]


@figure("s9-eqr-values", size=(FULL, 1.0), alt="A number line from 0 to 1 with tenths. The value 0.6 of 3 to 5 is a point, and the value two thirds of 2 to 3 and of 4 to 6 is one point a little to the right.")
def values(c):
    assert F(2, 3) == F(4, 6) and F(3, 5) < F(2, 3)
    c.path([(0, 0), (L + 0.4, 0)], color="ink", width=0.6, arrow="->")
    for k in range(11):
        c.path([(k * L / 10, -0.08), (k * L / 10, 0.08)], color="ink", width=0.5)
    for v in (0, 1):
        c.label((v * L, -0.08), str(v), pos="below", size="small", gap=2)
    c.label((0.5 * L, -0.08), "0.5", pos="below", size="small", gap=2)
    done = set()
    for (a, b), pos in PTS:
        x = float(F(a, b)) * L
        c.point((x, 0), color="accent", r=2.4)
        if F(a, b) in done:
            continue
        done.add(F(a, b))
        same = [f"{p}:{q}" for (p, q), _ in PTS if F(p, q) == F(a, b)]
        txt = r",\ ".join(s.replace(":", r"\,:\,") for s in same) + r"\ \to\ " + nf(F(a, b))
        c.label((x, 0.1 if pos == "above" else -0.1), txt, pos=pos, size="small", gap=3)
