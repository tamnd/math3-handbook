"""C17, Chapter 5, fig:mxmn-fejer. Alternating projections between a disk and a half-plane.

D is the closed unit disk about 0 and E = {x1 + x2 >= 1.2}. The iteration is x_{k+1} = P_D P_E x_k from
x0 = (2.2, -1). The point x0 lies on the edge of E, so x1 = x0/|x0| = (0.9104, -0.4138). Then
P_E x1 = (1.2621, -0.0621) and x2 = (0.9988, -0.0491). The point z = (0.6, 0.6) lies in D cap E, and the
distances |x_k - z| = 2.2627, 1.0602, 0.7618 decrease (Fejer monotonicity). The iterates tend to the corner
(0.6 + sqrt(0.14), 0.6 - sqrt(0.14)) = (0.9742, 0.2258) of D cap E.
"""

import numpy as np

from mhb.figlib import FULL, figure

Z = np.array([0.6, 0.6])
X0 = np.array([2.2, -1.0])
N = np.array([1.0, 1.0]) / np.sqrt(2.0)


def p_d(x):
    r = np.linalg.norm(x)
    return x if r <= 1 else x / r


def p_e(x):
    s = x[0] + x[1]
    return x if s >= 1.2 else x + (1.2 - s) / 2 * np.array([1.0, 1.0])


XS, YS = [X0], []
for _ in range(12):
    YS.append(p_e(XS[-1]))
    XS.append(p_d(YS[-1]))
assert np.linalg.norm(Z) < 1 and Z.sum() >= 1.2
assert np.allclose(YS[0], X0)
assert np.allclose(XS[1], (0.9104, -0.4138), atol=1e-4)
assert np.allclose(YS[1], (1.2621, -0.0621), atol=1e-4)
assert np.allclose(XS[2], (0.9988, -0.0491), atol=1e-4)
R = [float(np.linalg.norm(x - Z)) for x in XS]
assert np.allclose(R[:3], (2.2627, 1.0602, 0.7618), atol=1e-4)
assert all(R[k + 1] <= R[k] + 1e-12 for k in range(len(R) - 1))
CORNER = np.array([0.6 + np.sqrt(0.14), 0.6 - np.sqrt(0.14)])
assert abs(np.linalg.norm(CORNER) - 1) < 1e-12 and abs(CORNER.sum() - 1.2) < 1e-12
assert np.linalg.norm(XS[-1] - CORNER) < 0.02

ALT = ("A shaded unit disk D and a shaded half-plane E above the line x_1 + x_2 = 1.2 overlap in a small lens. "
       "From x_0 = (2.2, -1) a zigzag path goes to the circle, then to the line, then back to the circle, and "
       "moves up toward the lower corner of the lens. Three dashed circles about the point z = (0.6, 0.6) pass "
       "through x_0, x_1 and x_2, and each circle is smaller than the one before.")

LINE = [(-1.6, 2.8), (2.8, -1.6)]


@figure("c17-mxmn-fejer", size=(FULL, 3.0), alt=ALT)
def fejer(c):
    c.view(-1.8, 3.0, -1.8, 3.0)
    c.region([(-1.6, 2.8), (2.8, -1.6), (2.8, 2.8)], color="series2", k=0.85)
    c.region([(np.cos(s), np.sin(s)) for s in np.linspace(0, 2 * np.pi, 144, endpoint=False)], color="series1", edge="series1")
    c.segment(*LINE, color="series2", width=0.8)
    for r in R[:3]:
        c.circle(tuple(Z), r, color="muted", dash="dashed", width=0.6)
    pts = []
    for x, y in zip(XS[:-1], YS):
        pts += [tuple(x), tuple(y)]
    c.path(pts[1:9], color="ink", width=0.8)
    for x in XS[:3]:
        c.point(tuple(x), r=1.4)
    c.point(tuple(Z), r=1.4, hollow=True)
    c.label(tuple(Z), "z", pos="below left", gap=3)
    c.label(tuple(XS[0]), "x_0", pos="right", gap=3)
    c.label(tuple(XS[1]), "x_1", pos="below left", gap=3)
    c.label(tuple(XS[2]), "x_2", pos="left", gap=3)
    c.label((-0.55, -0.35), "D", pos="center", color="series1")
    c.label((2.2, 2.2), "E", pos="center", color="series2")
