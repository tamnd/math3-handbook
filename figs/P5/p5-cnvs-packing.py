"""P5, Chapter 8, fig:cnvs-packing. Separated points with their disks, and an estimate.

The program checks that all distances of the points are at least 2s, that the first two points have the distance 2s,
and that the estimate T lies in the disk of one point, which is then the only nearest one.
"""

import numpy as np

from mhb.figlib import WIDE, figure, tint

S = 0.8
POINTS = np.array([(0, 0), (1.6, 0), (3.5, 0.3), (0.7, 1.7), (2.6, 1.9), (4.6, 1.8)])
GAPS = np.array([np.linalg.norm(p - q) for i, p in enumerate(POINTS) for q in POINTS[:i]])
T = np.array([2.25, 1.55])
FAR = np.linalg.norm(POINTS - T, axis=1)
assert np.all(GAPS >= 2 * S - 1e-12) and np.isclose(GAPS[0], 2 * S)
assert FAR.argmin() == 4 and FAR[4] < S and np.all(np.delete(FAR, 4) > S)

ALT = ("Six points in the plane with disks of the same radius around them. Two disks touch, and no two overlap. The "
       "distance of the two points with touching disks is marked as 2 s. A radius of another disk is marked as s. The "
       "estimate T lies inside the disk of one point, and a dashed line joins it to this point.")


@figure("p5-cnvs-packing", size=(WIDE, 2.3), alt=ALT)
def packing(c):
    for i, p in enumerate(POINTS):
        c.circle(p, S, fill=tint("accent", 0.85) if i == 4 else None, color="accent", width=0.9)
        c.point(p, color="accent", r=2)
    c.arrow(POINTS[0] + [0.08, 0], POINTS[1] - [0.08, 0], both=True, width=0.8)
    c.label((0.4, 0), "2s", pos="above", size="footnotesize", gap=4)
    c.arrow(POINTS[5], POINTS[5] + [S, 0], width=0.8)
    c.label(POINTS[5] + [S / 2, 0], "s", pos="above", size="footnotesize", gap=3)
    c.segment(T, POINTS[4], color="ink", width=0.7, dash="dashed")
    c.point(T, color="ink", r=2)
    c.label(T, "T", pos="below left", size="footnotesize", gap=3)
    c.label(POINTS[4], "\\theta_i", pos="above right", size="footnotesize", gap=3, color="accent")
