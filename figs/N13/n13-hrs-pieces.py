"""N13, Chapter 11, fig:hrs-pieces. The rings 2^j <= |x| < 2^(j+1), and the exponent e(p) = 1 - (n+1)/2 (2/p - 1)."""

import math
from fractions import Fraction as F

from mhb.figlib import FULL, figure


def e(n, s):
    return 1 - F(n + 1, 2) * (2 * s - 1)


for n in (2, 3, 5):
    assert e(n, F(n + 3, 2 * (n + 1))) == 0 and e(n, F(1, 2)) == 1
assert e(2, F(5, 6)) == 0 and e(3, F(3, 4)) == 0 and e(2, F(1)) == F(-1, 2) and e(3, F(1)) == -1

def ring(r):
    return [(r * math.cos(math.pi * k / 60), r * math.sin(math.pi * k / 60)) for k in range(120)]


ALT = ("Left: three rings around a small disc in the plane, each twice as wide as the one inside it, with the numbers j = 0, 1 "
       "and 2. Right: two falling lines over the values 1/p from 1/2 to 1. Both start at 1. The line for n = 2 is 0 at 5/6, and "
       "the line for n = 3 is 0 at 3/4.")


@figure("n13-hrs-pieces", size=(FULL * 0.95, 2.1), panels=2, share=False, aspect="auto", ratios=(1.0, 1.25), alt=ALT)
def pieces(c, g):
    c.view(-9.7, 9.7, -8.3, 8.3)
    for r, k in ((8, 0.88), (4, 0.7), (2, 0.45)):
        c.region(ring(r), color="series1", k=k, edge="series1", width=0.6)
    c.region(ring(1), color="white", k=0, edge="series1", width=0.6)
    for j in range(3):
        c.label((0, 1.5 * 2**j), f"{j}", pos="center", size="footnotesize")
    c.caption = "the rings $j = 0, 1, 2$"
    g.axes(0.5, 1, -1, 1, xlabel=r"\tfrac1p", ylabel="", xticks=[0.75, 5 / 6, 1], xticklabels=[r"\frac34", r"\frac56", "1"],
           yticks=[-1, 1], origin=(0.5, 0), zero="0", over=0.06)
    g.label((0.5, 0), r"\frac12", pos="below right", size="footnotesize", gap=3)
    g.label((0.5, 1.06), "e(p)", pos="right", size="footnotesize", gap=5)
    for n, col, dash in ((2, "series1", "solid"), (3, "series2", "dashed")):
        g.path([(0.5, 1), (1, float(e(n, F(1))))], color=col, width=1.2, dash=dash)
        g.point((float(F(n + 3, 2 * (n + 1))), 0), color=col, r=1.9)
    g.label((1, -0.5), "n = 2", pos="right", size="footnotesize", gap=3)
    g.label((1, -1), "n = 3", pos="right", size="footnotesize", gap=3)
    g.caption = "the exponent of a ring"
