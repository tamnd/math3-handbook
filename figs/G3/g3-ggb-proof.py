"""G3, Chapter 10, fig:ggb-proof.

Five triangles around an inner vertex v of a triangulation, drawn flat. Two of them, T_1 and T_2, share the edge from
v to p_1. Each of the two carries its positively oriented boundary, drawn a little inside the triangle, with the
triangle on its left. On the common edge the two boundaries run in opposite directions, so the integrals of the
geodesic curvature along it cancel in the proof of thm:ggb-gauss-bonnet-region. The arcs at v mark the interior
angles of the five triangles at v, which fill the full turn 2 pi.

The method: the program checks that each inset boundary runs counterclockwise (positive signed area), that the two
copies of the common edge have opposite directions, and that the five angles at v add up to 2 pi.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

V0 = np.zeros(2)
DEG = [10, 80, 150, 225, 295]
RAD = [1.6, 1.4, 1.55, 1.35, 1.5]
P = [r * np.array([math.cos(math.radians(d)), math.sin(math.radians(d))]) for d, r in zip(DEG, RAD)]
TRIS = [(V0, P[k], P[(k + 1) % 5]) for k in range(5)]


def area(pts):
    x, y = np.array(pts).T
    return float((x * np.roll(y, -1) - np.roll(x, -1) * y).sum() / 2)


def inset(t, s=0.16):
    c = sum(t) / 3
    return [c + (1 - s) * (q - c) for q in t]


def ang(u, w):
    return math.acos(float(u @ w) / (np.linalg.norm(u) * np.linalg.norm(w)))


assert all(area(t) > 0 for t in TRIS)
assert abs(sum(ang(P[k], P[(k + 1) % 5]) for k in range(5)) - 2 * math.pi) < 1e-12
# T_1 = (v, p_0, p_1) runs v -> p_0 -> p_1 -> v, so it runs the common edge from p_1 to v;
# T_2 = (v, p_1, p_2) runs it from v to p_1.
T1, T2 = TRIS[0], TRIS[1]
d1 = T1[0] - T1[2]
d2 = T2[1] - T2[0]
assert float(d1 @ d2) < 0
ALT = ("Five triangles around a central point v, like a fan. Two neighbouring triangles, T_1 and T_2, are shaded in "
       "two colours, and each has a closed loop of arrows just inside its sides, running counterclockwise. Along "
       "the side they share, the two loops run in opposite directions. Small arcs at v mark the five angles at v.")


def loop(ax, t, color):
    q = inset(t)
    for k in range(3):
        a, b = q[k], q[(k + 1) % 3]
        m = a + 0.58 * (b - a)
        ax.arrow(a, m, color=color, width=0.9)
        ax.segment(m, b, color=color, width=0.9)


@figure("g3-ggb-proof", size=(FULL * 0.55, 2.4), alt=ALT)
def proof(a):
    for k, t in enumerate(TRIS):
        if k == 0:
            a.region(list(t), color="series1", k=0.8)
        elif k == 1:
            a.region(list(t), color="series2", k=0.8)
        a.path(list(t), color="ink", width=0.6, closed=True)
    loop(a, T1, "series1")
    loop(a, T2, "series2")
    for k in range(5):
        a0, a1 = DEG[k], DEG[(k + 1) % 5] + (360 if k == 4 else 0)
        a.arc(tuple(V0), 0.2 + 0.07 * (k % 2), a0, a1, color="ink", width=0.6)
    a.point(V0)
    a.label(V0 + 0.42 * np.array([math.cos(math.radians(262)), math.sin(math.radians(262))]), r"\mathbf{v}",
            pos="center")
    a.label(P[1], r"\mathbf{p}_1", pos="above")
    a.label(sum(T1) / 3 + np.array([0.12, -0.12]), "T_1", pos="center")
    a.label(sum(T2) / 3 + np.array([0.05, 0.1]), "T_2", pos="center")
