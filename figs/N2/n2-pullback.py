"""N2, Chapter 16, fig:df-pullback.

The polar map P(r, theta) = (r cos theta, r sin theta). (a) The (r, theta)-plane with a grid of step 0.5 in r and 0.2
in theta, the point (r, theta) = (1.5, 0.6), the vectors e_1 and e_2 at it, and the shaded cell [1.5, 2] x [0.6, 0.8].
(b) The image in the (x, y)-plane: the grid becomes circles and rays, the cell becomes a shaded piece of a ring, and
the vectors become DP e_1 = (cos theta, sin theta) and DP e_2 = r (-sin theta, cos theta), with their parallelogram
completed by dashed sides.

The method: plain drawing in the plane. The program computes DP by central differences at (1.5, 0.6), checks the two
columns against the formulas of the caption, and checks that the area of their parallelogram, det DP, is r = 1.5.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure


def P(r, th):
    return np.array([r * math.cos(th), r * math.sin(th)])


R0, T0, H = 1.5, 0.6, 1e-6
D1 = (P(R0 + H, T0) - P(R0 - H, T0)) / (2 * H)
D2 = (P(R0, T0 + H) - P(R0, T0 - H)) / (2 * H)
assert np.allclose(D1, [math.cos(T0), math.sin(T0)], atol=1e-8)
assert np.allclose(D2, R0 * np.array([-math.sin(T0), math.cos(T0)]), atol=1e-8)
assert abs(D1[0] * D2[1] - D1[1] * D2[0] - R0) < 1e-8
CELL = [(1.5, 0.6), (2.0, 0.6), (2.0, 0.8), (1.5, 0.8)]
RS = [0.5, 1.0, 1.5, 2.0, 2.5]
TS = [0.2 * k for k in range(9)]
ALT = ("Left: the r, theta plane with a rectangular grid. At the point (1.5, 0.6) two arrows e1 and e2 point right "
       "and up, and the grid cell to the upper right of the point is shaded. Right: the x, y plane with circles and "
       "rays, the image of the grid. The shaded cell has become a piece of a ring. At the image point two arrows point "
       "along the ray outward and along the circle counterclockwise, the second one 1.5 times as long, and dashed "
       "lines complete their parallelogram.")


@figure("n2-pullback", size=(FULL, 2.4), panels=2, share=False, alt=ALT)
def pullback(a, b):
    a.axes(0, 2.8, 0, 1.75, xlabel="r", ylabel=r"\theta", xticks=(1, 2), yticks=(0.6, 1.2))
    for r in RS:
        a.segment((r, 0), (r, 1.6), color="light", width=0.4)
    for t in TS:
        a.segment((0, t), (2.5, t), color="light", width=0.4)
    a.region(CELL, color="accent", k=0.7)
    a.arrow((R0, T0), (R0 + 1, T0), color="accent", label=r"\mathbf{e}_1", pos="below")
    a.arrow((R0, T0), (R0, T0 + 1), color="accent", label=r"\mathbf{e}_2", pos="left")
    a.point((R0, T0), r=1.4)
    a.caption = r"the $(r, \theta)$-plane"
    b.axes(-1.0, 2.6, 0, 2.6, xticks=(1, 2), yticks=(1, 2))
    for r in RS:
        b.path([P(r, t) for t in np.linspace(0, 1.6, 50)], color="light", width=0.4)
    for t in TS:
        b.segment(P(0, t), P(2.5, t), color="light", width=0.4)
    ring = [P(r, 0.6) for r in np.linspace(1.5, 2, 6)] + [P(2, t) for t in np.linspace(0.6, 0.8, 12)]
    ring += [P(r, 0.8) for r in np.linspace(2, 1.5, 6)] + [P(1.5, t) for t in np.linspace(0.8, 0.6, 12)]
    b.region(ring, color="accent", k=0.7)
    p = P(R0, T0)
    b.segment(p + D1, p + D1 + D2, color="accent", width=0.6, dash="dashed")
    b.segment(p + D2, p + D1 + D2, color="accent", width=0.6, dash="dashed")
    b.arrow(p, p + D1, color="accent", label=r"D\mathbf{P} \, \mathbf{e}_1", pos="right")
    b.arrow(p, p + D2, color="accent")
    b.label(p + D2, r"D\mathbf{P} \, \mathbf{e}_2", pos="above", color="accent", halo=True)
    b.point(p, r=1.4)
    b.caption = r"the $(x, y)$-plane"
