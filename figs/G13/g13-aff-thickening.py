"""G13, Chapter 2, fig:aff-thickening. A point, its thickenings on a line, and tangent directions in the plane.

The ring k[x]/(x^n) has the basis 1, x, ..., x^(n-1). The program finds this length by listing the monomials that the
ideal does not contain, and does the same for (x, y)^2 in k[x, y].
"""

import math

from mhb.figlib import FULL, figure, tint

LENGTH = {n: len([i for i in range(10) if i < n]) for n in (1, 2, 3)}
assert LENGTH == {1: 1, 2: 2, 3: 3}
assert [(i, j) for i in range(4) for j in range(4) if i + j < 2] == [(0, 0), (0, 1), (1, 0)]
DIRECTIONS = [(1, 0), (math.cos(0.9), math.sin(0.9)), (math.cos(2.3), math.sin(2.3))]

ALT = ("Left, three lines, each with a point at the origin. The first point is alone, with the ring k. The second carries a "
       "short bar, with the ring k[x]/(x^2). The third carries a longer bar, with the ring k[x]/(x^3). Right, the plane "
       "with a point p, a small shaded disk around it, and three arrows from p in different directions.")


@figure("g13-aff-thickening", size=(FULL, 1.95), panels=2, alt=ALT)
def thickening(a, b):
    for n in (1, 2, 3):
        y = 1.2 * (2 - n)
        a.segment((-1.3, y), (1.3, y), color="muted", width=0.6)
        if n > 1:
            a.segment((-0.28 * (n - 1), y), (0.28 * (n - 1), y), color=tint("accent", 0.35), width=5.0)
        a.point((0, y), color="ink")
        a.label((1.6, y), "k" if n == 1 else f"k[x]/(x^{n})", pos="right", size="small")
    b.polygon([(-2, -1.5), (2, -1.5), (2, 1.5), (-2, 1.5)], color="muted", width=0.4)
    b.circle((0, 0), 0.42, color=None, fill=tint("accent", 0.7))
    for u, v in DIRECTIONS:
        b.arrow((0, 0), (1.1 * u, 1.1 * v), color="accent", width=1.1)
    b.point((0, 0), color="ink")
    b.label((0, -0.42), "p", pos="below", size="small", gap=3)
    b.label((-2, 1.5), r"\mathbb{A}^2_k", pos="below right", size="small", gap=3)
