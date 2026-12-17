"""N10, Chapter 1, fig:orb-rotation. The first 30, 100 and 300 points of the orbit of 0 under the rotation of the
circle by alpha = (sqrt 5 - 1)/2, drawn as short ticks on the unit circle at the angles 2 pi n alpha.

The program checks the three distance theorem on the way: for each N drawn, the N points cut the circle into arcs of
at most three lengths. It also checks that the largest gap shrinks: below 1/10 of the circle for N = 30 and below
1/100 for N = 300.
"""

import math

from mhb.figlib import FULL, figure, style

ALPHA = (math.sqrt(5) - 1) / 2
NS = [30, 100, 300]


def gaps(n):
    pts = sorted((k * ALPHA) % 1 for k in range(n))
    return [b - a for a, b in zip(pts, pts[1:])] + [1 + pts[0] - pts[-1]]


for n in NS:
    g = gaps(n)
    distinct = sorted(set(round(x, 9) for x in g))
    assert len(distinct) <= 3, (n, distinct)
assert max(gaps(30)) < 0.1 and max(gaps(300)) < 1 / 100

ALT = ("Three unit circles, each with short accent ticks at the points of one orbit of an irrational rotation. "
       "With 30 points the ticks are spread out with visible gaps; with 100 they are closer; with 300 they cover "
       "the circle almost evenly. The starting point 0 is marked on the right of each circle.")


@figure("n10-orb-rotation", size=(FULL, 1.9), panels=3, alt=ALT)
def rotation(*cs):
    for c, n in zip(cs, NS):
        c.view(-1.3, 1.3, -1.3, 1.3)
        c.circle((0, 0), 1, color="muted", width=style.CONSTR)
        L = 0.12 if n < 300 else 0.09
        w = style.VECTOR if n < 300 else 0.4
        for k in range(n):
            t = 2 * math.pi * ((k * ALPHA) % 1)
            u = (math.cos(t), math.sin(t))
            c.path([(u[0] * (1 - L), u[1] * (1 - L)), (u[0] * (1 + L), u[1] * (1 + L))], color="accent", width=w)
        c.point((1, 0), color="ink", r=1.6)
        c.caption = f"{n} points"
