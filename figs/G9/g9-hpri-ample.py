"""G9, Chapter 11, fig:hpri-ample. Three slices of the relation of immersions.

(a) The plane without the origin. (b) Space without a line. (c) The plane without a line: two half planes. The program checks that
the origin is the middle of two points of the slice in (a), and that no point of the line is the middle of two points
of one half plane in (c).
"""

import numpy as np

from mhb.figlib import FULL, figure
from mhb.figlib.space import Camera, box_edges

CAM = Camera(-62, 20)
P, Q = np.array([-0.55, -0.62]), np.array([0.55, 0.62])
assert np.allclose((P + Q) / 2, 0) and np.linalg.norm(P) > 0
DIRECTION = np.array([np.cos(0.45), np.sin(0.45)])
NORMAL = np.array([-DIRECTION[1], DIRECTION[0]])
R = np.random.default_rng(1).normal(size=(1000, 2, 2)) @ NORMAL
assert all(abs(x + y) > 0 for x, y in R if x * y > 0)
U = np.array([0.62, 0.35, 0.7])

ALT = ("Three panels. On the left, a shaded square with a hollow point in the middle and a segment whose middle is "
       "this point. In the middle, a shaded box with a dashed line through it. On the right, a square that a white "
       "strip with a dashed line cuts into two parts with different shades.")


@figure("g9-hpri-ample", size=(FULL, 1.75), panels=3, ratios=(1, 1.1, 1), share=False, alt=ALT)
def ample(a, b, c):
    a.view(-1.15, 1.15, -1.15, 1.15)
    a.region([(-1, -1), (1, -1), (1, 1), (-1, 1)], color="series1", k=0.82)
    a.segment(P, Q, color="ink", width=0.7)
    a.point(P, "w_1", pos="left", color="ink")
    a.point(Q, "w_2", pos="right", color="ink")
    a.point((0, 0), r"\mathbf{0}", pos="below right", color="series2", hollow=True, r=2.2, gap=5)
    b.camera = CAM
    s = 0.85
    faces = [[(-s, -s, -s), (s, -s, -s), (s, s, -s), (-s, s, -s)], [(-s, s, -s), (s, s, -s), (s, s, s), (-s, s, s)],
             [(-s, -s, -s), (-s, s, -s), (-s, s, s), (-s, -s, s)]]
    for f in faces:
        b.path(f, color=None, fill="series1!14", closed=True)
    for p, q in box_edges((-s, -s, -s), (s, s, s)):
        b.path([p, q], color="muted", width=0.4)
    k = s / U.max()
    b.path([-1.35 * k * U, 1.35 * k * U], color="series2", width=1.6, dash="dashed")
    b.label(1.35 * k * U, "L(H)", pos="right", color="series2")
    c.view(-1.15, 1.15, -1.15, 1.15)
    t = DIRECTION[1] / DIRECTION[0]
    e = 0.035
    c.region([(-1, -t + e), (1, t + e), (1, 1), (-1, 1)], color="series1", k=0.82)
    c.region([(-1, -t - e), (1, t - e), (1, -1), (-1, -1)], color="series3", k=0.72)
    c.path([(-1.1, -1.1 * t), (1.1, 1.1 * t)], color="series2", width=1.6, dash="dashed")
    c.label((-0.62, -0.52), "L(H)", pos="center", color="series2")
