"""N10, Chapter 11, fig:erg-rotation. The points k alpha mod 1 on the circle, alpha = (sqrt 5 - 1)/2.

The left panel draws the points for k = 0, ..., 9 with their indices, the right panel for k = 0, ..., 199. The
program checks the three gap theorem on both: the arcs between neighbouring points have at most three lengths, and
when there are three the largest is the sum of the other two. It checks the lengths 0.0557, 0.0902 and 0.1459
for N = 10, and 0.0050, 0.0081 and 0.0132 for N = 100 (the same numbers as the Go package examples/N10/ergodic),
and the two lengths for N = 200.
"""

import math

from mhb.figlib import FULL, figure, style

from ergkit import GOLDEN, distinct, gaps

P10 = [(k * GOLDEN) % 1 for k in range(10)]
P200 = [(k * GOLDEN) % 1 for k in range(200)]
P100 = P200[:100]
for pts in (P10, P100, P200):
    g = distinct(gaps(pts))
    assert len(g) <= 3 and (len(g) < 3 or abs(g[2] - g[0] - g[1]) < 1e-12)
assert [round(v, 4) for v in distinct(gaps(P10))] == [0.0557, 0.0902, 0.1459]
assert [round(v, 4) for v in distinct(gaps(P100))] == [0.0050, 0.0081, 0.0132]
G200 = distinct(gaps(P200))
assert len(G200) == 3 and [round(v, 4) for v in G200] == [0.0031, 0.0050, 0.0081]


def at(t, r=1.0):
    return (r * math.cos(2 * math.pi * t), r * math.sin(2 * math.pi * t))


ALT = ("Two circles. On the left ten dots numbered 0 to 9, spread around the circle with gaps of three sizes. On "
       "the right two hundred short ticks around the circle, so evenly spread that the circle looks uniformly "
       "covered.")


@figure("n10-erg-rotation", size=(FULL, 2.3), panels=2, share=False, alt=ALT)
def rotation(a, b):
    for cv in (a, b):
        cv.view(-1.35, 1.35, -1.35, 1.35)
        cv.circle((0, 0), 1, color="muted", width=style.CONSTR)
    for k, t in enumerate(P10):
        a.point(at(t), color="accent", r=1.9)
        a.label(at(t, 1.2), str(k), pos="center", size="footnotesize")
    a.caption = "$N = 10$"
    for t in P200:
        b.segment(at(t, 0.9), at(t, 1.1), color="accent", width=style.CTRL)
    b.caption = "$N = 200$"
