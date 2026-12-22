"""N11, Chapter 12, fig:esy-hedgehog. The field x/|x| on a plane through 0, and its first component against the angle.

The program checks that the first component on the circles of radius 1 and 1/1000 is the same.
"""

import math

from mhb.figlib import FULL, figure

for T in range(12):
    X, Y = math.cos(T / 2), math.sin(T / 2)
    assert abs(X / math.hypot(X, Y) - (X / 1000) / math.hypot(X / 1000, Y / 1000)) < 1e-12
RINGS = [(0.04, 8), (0.30, 12), (0.56, 20), (0.82, 28)]

ALT = ("(a) Arrows in a disk. They all point away from the center and have the same length. (b) The cosine curve "
       "over one full turn: it falls from 1 at 0 to -1 at the angle pi and rises to 1 again.")


@figure("n11-esy-hedgehog", size=(FULL * 0.95, 2.5), panels=2, aspect="auto", alt=ALT)
def draw(one, two):
    one.aspect = "equal"
    one.view(-1.06, 1.06, -1.06, 1.06)
    for r, m in RINGS:
        for k in range(m):
            a = 2 * math.pi * (k + 0.5) / m
            p = (math.cos(a), math.sin(a))
            one.arrow((r * p[0], r * p[1]), ((r + 0.2) * p[0], (r + 0.2) * p[1]), color="accent", width=0.9)
    one.point((0, 0), r=1.6, color="ink")
    end = 2 * math.pi
    two.axes(0, end, -1.2, 1.2, xlabel=r"\theta", ylabel="u^1", xticks=[math.pi, end], xticklabels=[r"\pi", r"2\pi"],
             yticks=[-1, 1], over=0.05)
    two.path([(end * i / 200, math.cos(end * i / 200)) for i in range(201)], color="accent", width=1.5)
