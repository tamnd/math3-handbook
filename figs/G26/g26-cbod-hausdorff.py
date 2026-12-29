"""G26, Chapter 2, fig:cbod-hausdorff. Two bodies, each in the parallel body of the other.

K is the unit disc and L a triangle. The program finds eps = d_H(K, L) in two ways: as the largest difference of the
support functions over many directions (prop:cbod-metric), and from the distances of points, with the largest
distance of a corner of L from K and the largest distance of a boundary point of K from L. It checks that the two
agree, then draws K + eps B around L and L + eps B around K.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

TRI = np.array([[-0.95, -0.75], [1.55, -0.5], [0.05, 1.25]])


def h_tri(u):
    return np.max(TRI @ u, axis=0)


th = np.linspace(0, 2 * math.pi, 20000, endpoint=False)
U = np.array([np.cos(th), np.sin(th)])
EPS = float(np.max(np.abs(1.0 - h_tri(U))))


def dist_to_tri(x):
    """Distance from x to the triangle (0 inside)."""
    inside = all((TRI[(i + 1) % 3] - TRI[i])[0] * (x - TRI[i])[1] - (TRI[(i + 1) % 3] - TRI[i])[1] * (x - TRI[i])[0]
                 >= 0 for i in range(3))
    if inside:
        return 0.0
    d = []
    for i in range(3):
        a, b = TRI[i], TRI[(i + 1) % 3]
        t = np.clip(np.dot(x - a, b - a) / np.dot(b - a, b - a), 0, 1)
        d.append(np.linalg.norm(x - a - t * (b - a)))
    return min(d)


d1 = max(max(np.linalg.norm(p) - 1, 0) for p in TRI)
d2 = max(dist_to_tri(np.array([math.cos(t), math.sin(t)])) for t in th[::10])
assert abs(max(d1, d2) - EPS) < 1e-4, (d1, d2, EPS)
assert abs(d1 - EPS) < 1e-4          # the far corner of L touches K + eps B


def rounded_tri(r, n=30):
    pts = []
    for i in range(3):
        p, q, s = TRI[i - 1], TRI[i], TRI[(i + 1) % 3]
        n0 = np.array([(q - p)[1], -(q - p)[0]]) / np.linalg.norm(q - p)
        n1 = np.array([(s - q)[1], -(s - q)[0]]) / np.linalg.norm(s - q)
        a0, a1 = math.atan2(n0[1], n0[0]), math.atan2(n1[1], n1[0])
        if a1 < a0:
            a1 += 2 * math.pi
        for t in np.linspace(a0, a1, n):
            pts.append(q + r * np.array([math.cos(t), math.sin(t)]))
    return np.array(pts)


ALT = ("Two panels with the same disc K and triangle L. Left: a dashed circle, the disc enlarged by eps, holds the "
       "triangle and touches one of its corners. Right: a dashed triangle with round corners, the triangle enlarged by "
       "eps, holds the disc.")


@figure("g26-cbod-hausdorff", size=(FULL, 2.4), panels=2, cols=2, alt=ALT)
def hausdorff(left, right):
    for c in (left, right):
        c.circle((0, 0), 1.0, color="accent", width=0.8)
        c.polygon(TRI, color="ink", width=0.8)
        c.label((-0.62, 0.45), "K", pos="center")
        c.label((0.75, -0.25), "L", pos="center")
    left.circle((0, 0), 1 + EPS, color="muted", dash="dashed", width=0.6)
    far = TRI[np.argmax(np.linalg.norm(TRI, axis=1))]
    left.point(far, r=1.2)
    left.label((0, -(1 + EPS)), r"K + \varepsilon B", pos="below")
    right.polygon(rounded_tri(EPS), color="muted", dash="dashed", width=0.6)
    right.label((0.3, -0.72 - EPS), r"L + \varepsilon B", pos="below")
