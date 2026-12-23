"""G9, Chapter 6, fig:mrse-cp2. The function |z1|^2 + 2|z2|^2 on CP^2 as an affine function on a triangle.

A point of CP^2 with |z0|^2 + |z1|^2 + |z2|^2 = 1 goes to (|z0|^2, |z1|^2, |z2|^2), a point of the triangle. The corners are
drawn at the heights 0, 1, 2 of the function, so its levels are horizontal lines. The program counts the edges that go down
from each corner: 0, 1, 2. The index is twice this number.
"""

import numpy as np

from mhb.figlib import FULL, figure

P = [np.array(p, float) for p in ((0.0, 0.0), (1.9, 1.0), (0.0, 2.0))]
DOWN = [sum(P[j][1] < P[k][1] for j in range(3)) for k in range(3)]
assert DOWN == [0, 1, 2]
for w in np.random.default_rng(1).dirichlet((1, 1, 1), 20):
    assert abs(sum(c * p for c, p in zip(w, P))[1] - (w[1] + 2 * w[2])) < 1e-12

ALT = ("A triangle with the corners p0 at the bottom, p1 at the right in the middle and p2 at the top. Dotted horizontal lines "
       "are the levels of the function, with the values 0, 1 and 2 at the corners. The edges have arrows that point down. No "
       "edge goes down from p0, which has index 0, one goes down from p1, which has index 2, and two go down from p2, which "
       "has index 4.")


@figure("g9-mrse-cp2", size=(FULL * 0.6, 2.0), alt=ALT)
def cp2(a):
    a.view(-0.75, 2.95, -0.32, 2.32)
    a.polygon(P, color=None, fill="series1!10")
    for k in range(9):
        y = k / 4
        x = 1.9 * (1 - abs(y - 1))
        if k % 4:
            a.segment((0, y), (x, y), color="muted", width=0.7, dash="dotted")
    a.segment((-0.45, 1), (1.9, 1), color="muted", width=0.7, dash="dotted")
    for y in (0, 2):
        a.segment((-0.45, y), (0, y), color="muted", width=0.7, dash="dotted")
    for y in range(3):
        a.label((-0.45, y), str(y), pos="left", gap=3, color="muted")
    for i, j in ((2, 1), (1, 0), (2, 0)):
        a.segment(P[i], P[j], color="series1", width=1.3)
        a.arrow(P[i], P[i] + 0.58 * (P[j] - P[i]), color="series1", width=1.3)
    for k, pos in enumerate(("below right", "right", "above right")):
        a.point(P[k], color="ink", r=2.2)
        a.label(P[k], rf"p_{k}, \ \lambda = {2 * DOWN[k]}", pos=pos, gap=5)
