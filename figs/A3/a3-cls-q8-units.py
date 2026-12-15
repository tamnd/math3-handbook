"""A3, Chapter 12, fig:cls-q8-units. The quaternion units and the rule ij = k.

Panel (a) puts i, j, k on a circle with arrows i -> j -> k -> i: the product of two units in the arrow direction is
the third unit, and against the arrows it is minus the third unit. Panel (b) draws the cycle graph of Q_8: the three
cyclic subgroups of order 4 as nested diamonds 1 -> u -> -1 -> -u -> 1 that share the points 1 and -1. The program
checks the rule of panel (a) and that each u in {i, j, k} has u^2 = -1.
"""

import math

from mhb.figlib import FULL, figure

UNIT = {("1", u): (1, u) for u in "1ijk"}
UNIT.update({(u, "1"): (1, u) for u in "1ijk"})
UNIT.update({("i", "i"): (-1, "1"), ("j", "j"): (-1, "1"), ("k", "k"): (-1, "1"), ("i", "j"): (1, "k"),
             ("j", "k"): (1, "i"), ("k", "i"): (1, "j"), ("j", "i"): (-1, "k"), ("k", "j"): (-1, "i"),
             ("i", "k"): (-1, "j")})
CYCLE = "ijk"
for n in range(3):
    a, b, c3 = CYCLE[n], CYCLE[(n + 1) % 3], CYCLE[(n + 2) % 3]
    assert UNIT[(a, b)] == (1, c3) and UNIT[(b, a)] == (-1, c3)
assert all(UNIT[(u, u)] == (-1, "1") for u in "ijk")

ALT = ("Two panels. (a) The letters i, j and k on a circle with arrows from i to j, from j to k and from k to i. "
       "(b) The cycle graph of Q8: the point 1 at the top and -1 at the bottom, and three nested diamonds through "
       "them, one with i and -i at its sides, one with j and -j and one with k and -k.")


@figure("a3-cls-q8-units", size=(FULL, 2.3), panels=2, alt=ALT)
def units(a, b):
    a.caption = r"$ij = k$, $jk = i$, $ki = j$"
    pts = {u: (math.cos(math.radians(90 + 120 * n)), math.sin(math.radians(90 + 120 * n))) for n, u in enumerate("ijk")}
    a.circle((0, 0), 1.0, color="light", width=0.5)
    for n in range(3):
        t0, t1 = 90 + 120 * n + 18, 90 + 120 * (n + 1) - 18
        arc = [(math.cos(math.radians(t)), math.sin(math.radians(t))) for t in range(t0, t1 + 1, 4)]
        a.path(arc, color="series1", width=0.8, arrow="->")
    for u, p in pts.items():
        a.label(p, u, pos="center", size="normalsize")
    b.caption = r"three cycles through $\pm 1$"
    one, minus = (0, 0.8), (0, -0.8)
    for w, u, col in ((0.45, "i", "series1"), (0.9, "j", "series2"), (1.35, "k", "series3")):
        pu, pm = (-w, 0), (w, 0)
        b.path([one, pu, minus, pm], color=col, width=0.7, closed=True)
        b.point(pu, color=col, r=1.6)
        b.point(pm, color=col, r=1.6)
        b.label(pu, u, pos="above left", size="footnotesize", color=col, gap=1.2)
        b.label(pm, "-" + u, pos="above right", size="footnotesize", color=col, gap=1.2)
    b.point(one, color="ink", r=1.8)
    b.point(minus, color="ink", r=1.8)
    b.label(one, "1", pos="above", size="footnotesize")
    b.label(minus, "-1", pos="below", size="footnotesize")
