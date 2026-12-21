"""G5, Chapter 9, fig:coh-circle-map. The map f_{2,1}(x, y) = exp(2 pi i (2x + y)) from the torus to the circle.

The torus is the unit square with (x, 0) glued to (x, 1) and (0, y) glued to (1, y): a runs to the right along the
bottom and the top, b runs up the left and the right side. The level set f_{2,1} = -1 is the set of the lines
2x + y = 1/2 + j for integers j; inside the square these are three segments, which close up to one curve on the
torus. At the right the unit circle carries the point -1, and an arrow labelled f_{2,1} goes from the square to the
circle. The program clips the lines to the square, checks that each segment ends on the boundary, that the level
set meets the open bottom side in 2 points (at x = 1/4 and 3/4) and the open left side in 1 point (at y = 1/2),
and that the ends of the segments match under the gluing, so that they form one closed curve.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

P, Q = 2, 1


def segments():
    out = []
    for j in range(-1, 4):
        s = 0.5 + j
        pts = set()
        for x in (0.0, 1.0):
            y = s - P * x
            if 0 <= y <= 1:
                pts.add((x, y))
        for y in (0.0, 1.0):
            x = (s - Q * y) / P
            if 0 <= x <= 1:
                pts.add((x, y))
        if len(pts) == 2:
            out.append(tuple(sorted(pts)))
    return out


SEG = segments()
assert len(SEG) == 3
ends = [p for s in SEG for p in s]
bottom = sorted(x for x, y in ends if y == 0 and 0 < x < 1)
left = sorted(y for x, y in ends if x == 0 and 0 < y < 1)
assert bottom == [0.25, 0.75] and left == [0.5]


def glue(p):
    x, y = p
    return (x % 1.0, y % 1.0)


assert sorted(glue(p) for p in ends) == sorted([(0.25, 0.0), (0.25, 0.0), (0.75, 0.0), (0.75, 0.0),
                                                (0.0, 0.5), (0.0, 0.5)])
assert all(abs(math.cos(2 * math.pi * (P * x + Q * y)) + 1) < 1e-12 for x, y in ends)

ALT = ("A square with a pointing right on the bottom and the top and b pointing up on both sides. Three parallel "
       "coloured segments of slope -2 cross it: one from the bottom at x = 1/4 to the left side at height 1/2, one "
       "from the bottom at x = 3/4 to the top at x = 1/4, and one from the right side at height 1/2 to the top at "
       "x = 3/4. An arrow labelled f sub 2, 1 goes to a circle at the right, with the point -1 marked on it.")


@figure("g5-coh-circle-map", size=(FULL * 0.8, 1.9), alt=ALT)
def plot(c):
    c.region([(0, 0), (1, 0), (1, 1), (0, 1)], color="accent", k=0.9)
    sides = {"a": [((0, 0), (1, 0)), ((0, 1), (1, 1))], "b": [((0, 0), (0, 1)), ((1, 0), (1, 1))]}
    for name, pair in sides.items():
        for p, q in pair:
            p, q = np.array(p, float), np.array(q, float)
            c.segment(p, q, width=0.7)
            c.arrow(p + 0.08 * (q - p), p + 0.2 * (q - p), width=0.9)
            m = (p + q) / 2
            out = m - np.array([0.5, 0.5])
            c.label(m, name, pos=float(np.degrees(np.arctan2(out[1], out[0]))), size="footnotesize")
    for p, q in SEG:
        c.segment(p, q, color="accent", width=1.4)
    for p in ends:
        c.point(p, r=1.5, color="accent")
    c.label((0.75, 0.5), "f_{2,1} = -1", pos="center", size="scriptsize")
    c.arrow((1.3, 0.5), (1.95, 0.5), width=0.7, label="f_{2,1}", pos="above", at=0.5)
    cx, r = 2.65, 0.45
    c.circle((cx, 0.5), r, color="ink", width=0.8)
    c.point((cx - r, 0.5), "-1", pos="left", color="accent", r=2.0, lcolor="ink", size="footnotesize")
    c.point((cx + r, 0.5), "1", pos="right", r=1.6, size="footnotesize")
    c.label((cx, 0.5 + r), "S^1", pos="above", size="footnotesize")
    c.view(-0.3, 3.35, -0.25, 1.25)
