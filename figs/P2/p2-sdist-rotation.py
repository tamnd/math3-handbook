"""P2, Chapter 2, fig:sdist-rotation (03-sdist-orthogonal.md). A rotation leaves the standard normal law alone.

The method: with the seed 1, 1500 draws of Z ~ N_2(0, I), and their images under the rotation by 50 degrees. The
three marked points are the first draws with the length between 1.8 and 2.6 in each of the sectors around 20, 140
and 260 degrees (within 40 degrees); the right panel moves each along the arc of its circle. The program checks
that for each cloud the two sample variances are within 0.04 of 1 and the sample correlation within 0.04 of 0.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

Z = np.random.default_rng(1).normal(size=(1500, 2))
TH = math.radians(50)
Q = np.array([[math.cos(TH), -math.sin(TH)], [math.sin(TH), math.cos(TH)]])
Y = Z @ Q.T
for C in (Z, Y):
    c = np.cov(C.T)
    assert abs(c[0, 0] - 1) < 0.04 and abs(c[1, 1] - 1) < 0.04 and abs(c[0, 1] / math.sqrt(c[0, 0] * c[1, 1])) < 0.04
assert np.abs(Z).max() < 4.5 and np.abs(Y).max() < 4.5
R = np.hypot(Z[:, 0], Z[:, 1])
ANG = np.degrees(np.arctan2(Z[:, 1], Z[:, 0])) % 360
MARK = []
for a0 in (20, 140, 260):
    ok = np.where((R > 1.8) & (R < 2.6) & (np.abs((ANG - a0 + 180) % 360 - 180) < 40))[0]
    MARK.append(int(ok[0]))

ALT = ("Two round clouds of 1500 points that look alike. Left: the draws with three points marked. Right: the "
       "rotated draws, with the three marked points moved counterclockwise by 50 degrees along circular arcs.")


@figure("p2-sdist-rotation", size=(FULL, 2.4), panels=2, aspect="equal", alt=ALT)
def rotation(a, b):
    for c, pts, name in ((a, Z, r"$\mathbf{Z}$"), (b, Y, r"$Q\mathbf{Z}$")):
        c.axes(-4.5, 4.5, -4.5, 4.5, xlabel="z_1", ylabel="z_2", xticks=[-4, -2, 2, 4], yticks=[-4, -2, 2, 4])
        for p in pts:
            c.point(p, color="series1", r=0.5)
        c.caption = name
    for i in MARK:
        a.point(Z[i], color="series2", r=2.0)
        b.point(Z[i], color="series2", r=1.8, hollow=True)
        b.arc((0, 0), R[i], ANG[i], ANG[i] + 50, color="series2", width=0.8, arrow="->")
        b.point(Y[i], color="series2", r=2.0)
