"""N9, Chapter 4, fig:pgn-exterior-ball. A region with an exterior ball at a boundary point, and the barrier.

(a) Near x_0 = 0 the region lies below the curve y = x^2/4. The ball has the radius 0.8 and the smaller one 0.4. The
program checks that the balls lie above the curve and touch it only at x_0. (b) 1/R - 1/|x - a| for R = 1; it is 0 at
distance 1, positive beyond, and it tends to 1.
"""

import math

from mhb.figlib import FULL, figure

R = 0.8
W = 1.5
TOP = [(-W + W * i / 40, (-W + W * i / 40) ** 2 / 4) for i in range(81)]


# The rest of the boundary: a smooth curve from (W, W^2/4) around below to (-W, W^2/4), with matching tangents.
def bezier(p, q, r, s, n=60):
    out = []
    for i in range(n + 1):
        t = i / n
        b = ((1 - t) ** 3, 3 * t * (1 - t) ** 2, 3 * t * t * (1 - t), t ** 3)
        out.append(tuple(b[0] * p[k] + b[1] * q[k] + b[2] * r[k] + b[3] * s[k] for k in (0, 1)))
    return out


Y = W * W / 4
RIGHT = bezier((W, Y), (W + 0.6, Y + 0.45), (W + 0.9, -1.35), (0, -1.35))
REST = RIGHT + [(-x, y) for x, y in reversed(RIGHT)][1:]
BLOB = TOP + REST[1:]
for rad in (R, R / 2):
    for i in range(1, 360):
        a = 2 * math.pi * i / 360 - math.pi / 2
        x, y = rad * math.cos(a), rad + rad * math.sin(a)
        assert y > x * x / 4


def barrier(s):
    return 1 - 1 / s


assert barrier(1) == 0 and barrier(4) == 0.75

ALT = ("Two panels. Left: a region with a shallow dent in its upper boundary. A disc with the center a sits in the dent "
       "and touches the region at the point x_0. A disc of half the radius lies inside it and touches the same point. "
       "Right: a graph over the distance from a. It is 0 at distance 1, grows, and stays below 1.")


@figure("n9-pgn-exterior-ball", size=(FULL * 0.95, 2.2), panels=2, share=False, aspect="equal", alt=ALT)
def draw(a, b):
    a.view(-2.3, 2.3, -1.5, 1.8)
    a.region(BLOB, color="accent")
    a.path(BLOB, color="accent", width=1.1)
    a.circle((0, R), R, color="ink", width=0.9)
    a.circle((0, R / 2), R / 2, color="ink", width=0.7, dash="dashed")
    a.point((0, 0), color="ink")
    a.label((0, 0), "x_0", pos="below", size="footnotesize", gap=4)
    a.point((0, R), color="ink")
    a.label((0, R), "a", pos="above", size="footnotesize", gap=3)
    a.segment((0, R), (R * math.cos(0.5), R + R * math.sin(0.5)), color="muted", width=0.7)
    a.label((R * math.cos(0.5) / 2, R + R * math.sin(0.5) / 2), "R", pos="below right", size="footnotesize", gap=1)
    a.label((-1.0, -0.6), "U", pos="center", size="footnotesize")
    b.aspect = "auto"
    b.axes(0, 5, -0.6, 1.1, xlabel="|x - a|", ylabel="", xticks=[1, 2, 3], yticks=[1], over=0.12, zero="")
    b.helper((0, 1), (5, 1))
    b.path([(0.65 + 0.35 * i / 20, barrier(0.65 + 0.35 * i / 20)) for i in range(21)], color="muted", width=0.9,
           dash="dashed")
    b.path([(1 + i / 40, barrier(1 + i / 40)) for i in range(161)], color="accent", width=1.3)
    b.point((1, 0), color="ink")
    b.label((1, 0), "x_0", pos="above left", size="footnotesize", gap=4)
    b.label((2.4, barrier(2.4)), r"\beta", pos="below right", size="footnotesize", color="accent", gap=4)
