"""G6, Chapter 4, fig:hodg-projection. The projection theorem in the plane.

(a) The nearest point k to x = (0.7, 1.3) on the line K = {y = 0} is (0.7, 0), and x - k is orthogonal to K. (b) Two
points k_n and k_m of K, their midpoint b, and the parallelogram with the vertices x, k_n, k_n + k_m - x and k_m. The
program checks the parallelogram law for u = x - k_n and v = x - k_m.
"""

import numpy as np

from mhb.figlib import FULL, figure

X = np.array([0.7, 1.3])
K = np.array([X[0], 0.0])
KN, KM = np.array([0.25, 0.0]), np.array([1.55, 0.0])
MID = (KN + KM) / 2
OPP = KN + KM - X
u, v = X - KN, X - KM
assert abs((u + v) @ (u + v) + (u - v) @ (u - v) - 2 * u @ u - 2 * v @ v) < 1e-12
assert np.allclose(u + v, 2 * (X - MID)) and np.allclose(X - OPP, 2 * (X - MID))
T = np.linspace(-0.6, 2.2, 50)
assert all((X - (t, 0)) @ (X - (t, 0)) >= (X - K) @ (X - K) for t in T)

ALT = ("Two panels with a horizontal line K and a point x above it. (a) The perpendicular from x meets K at k with a "
       "right angle; its length is delta. A slanted dashed segment goes to another point k prime of K. (b) Two points k n "
       "and k m on K with their midpoint b. The parallelogram with the vertices x, k n, a point below K, and k m is "
       "shaded, and its diagonal from x passes through b.")


@figure("g6-hodg-projection", size=(FULL * 0.9, 2.15), panels=2, alt=ALT)
def plot(a, b):
    for ax in (a, b):
        ax.segment((-0.45, 0), (2.25, 0), color="ink", width=0.9)
        ax.label((2.25, 0), "K", pos="right", size="footnotesize")
    q = (1.7, 0)
    a.segment(X, K, color="series1", width=1.1)
    a.segment(X, q, color="muted", width=0.7, dash="dashed")
    a.right_angle(K, X, q)
    for p, s, pos in ((X, "x", "above"), (K, "k", "below"), (q, "k'", "below")):
        a.point(p, r=1.7)
        a.label(p, s, pos=pos, size="footnotesize")
    a.label((K + X) / 2, r"\delta", pos="left", size="footnotesize", color="series1")
    b.region([X, KN, OPP, KM], color="series1", k=0.88)
    b.polygon([X, KN, OPP, KM], color="series1", width=0.9)
    b.segment(X, OPP, color="series2", width=0.8, dash="dashed")
    b.segment((-0.45, 0), (2.25, 0), color="ink", width=0.9)
    b.point(OPP, r=1.3)
    for p, s, pos in ((X, "x", "above"), (KN, "k_n", "below left"), (KM, "k_m", "above right"), (MID, "b", "above right")):
        b.point(p, r=1.7)
        b.label(p, s, pos=pos, size="footnotesize")
