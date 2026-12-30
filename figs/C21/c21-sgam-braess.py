"""C21, Chapter 1, fig:sgam-braess. Braess's network before and after the new road.

There are 4000 drivers from s to t. The roads s -> A and B -> t take T/100 minutes with T drivers, and the roads
A -> t and s -> B take 45 minutes. The program checks the two equilibria of the text: with 2000 drivers on each of the
two routes each driver takes 65 minutes, and a driver who changes routes takes 45 + 2001/100 minutes; with the road
A -> B of time 0, all drivers on s -> A -> B -> t take 80 minutes, and a driver who leaves takes 85 minutes.
"""

import math
from fractions import Fraction as F

from mhb.figlib import FULL, figure

N = 4000
var = lambda k: F(k, 100)
before = var(2000) + 45
assert before == 65 and var(2001) + 45 > before
after = var(N) + 0 + var(N)
assert after == 80 and var(N) + 45 == 85 > after

S, A, B, T = (0.0, 0.0), (1.4, 0.75), (1.4, -0.75), (2.8, 0.0)
ROADS = [(S, A, "T/100", "above left"), (A, T, "45", "above right"), (S, B, "45", "below left"),
         (B, T, "T/100", "below right")]

ALT = ("Two networks with the nodes s on the left, A at the top, B at the bottom and t on the right. Arrows go from "
       "s to A and from B to t with the time T/100, and from A to t and from s to B with the time 45. Panel (a) has "
       "only these four roads, and each route takes 65 minutes. Panel (b) adds a vertical accent arrow from A down "
       "to B with the time 0, and each driver takes 80 minutes.")


def shorten(p, q, d=0.17):
    """The segment from p to q with d cut off at each end, so that the arrow stops short of the dots."""
    L = math.dist(p, q)
    return ((p[0] + d * (q[0] - p[0]) / L, p[1] + d * (q[1] - p[1]) / L),
            (q[0] - d * (q[0] - p[0]) / L, q[1] - d * (q[1] - p[1]) / L))


@figure("c21-sgam-braess", size=(FULL, 1.75), panels=2, alt=ALT)
def braess(left, right):
    for p, new in ((left, False), (right, True)):
        p.view(-0.4, 3.2, -1.05, 1.05)
        for u, v, t, side in ROADS:
            a, b = shorten(u, v)
            p.arrow(a, b, color="ink", width=0.8)
            p.label(((u[0] + v[0]) / 2, (u[1] + v[1]) / 2), t, pos=side, gap=3, size="footnotesize")
        if new:
            a, b = shorten(A, B)
            p.arrow(a, b, color="accent", width=1.1)
            p.label((A[0], 0), "0", pos="right", color="accent", gap=3, size="footnotesize")
        for q, name, pos in ((S, "s", "left"), (A, "A", "above"), (B, "B", "below"), (T, "t", "right")):
            p.point(q, r=1.8)
            p.label(q, name, pos=pos, gap=4)
        p.caption = r"$80$ minutes" if new else r"$65$ minutes"
