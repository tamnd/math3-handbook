"""G1, Chapter 5, fig:tcpt-separate. A compact set and a point outside it are separated in a Hausdorff space.

K is the filled ellipse x^2/AX^2 + y^2/AY^2 <= 1 and x is the point X0 outside it. For each of three points y_i of K the
program takes an open disc U_i of radius R about y_i and an open disc V_i of radius r_i about c_i that holds x, and it
checks that U_i and V_i are disjoint (|y_i - c_i| >= R + r_i), that the three sets U_i cover K (on a grid of K), and that
x lies in each V_i. The shaded set is the intersection of the V_i; its boundary is found along rays from x, since it
is convex and holds x. It misses the union of the U_i, which holds K.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

AX, AY, R = 1.2, 0.8, 0.9
X0 = np.array([3.0, 0.2])
YS = [np.array(p) for p in ((-0.75, 0.05), (0.05, 0.0), (0.8, 0.05))]
VS = [(X0 + np.array(o), r) for o, r in (((0.5, 0.6), 1.3), ((0.6, -0.5), 1.2), ((0.7, 0.1), 1.0))]
assert all(np.linalg.norm(y - c) >= R + r for y, (c, r) in zip(YS, VS))
assert all(np.linalg.norm(X0 - c) < r for c, r in VS)
for gx in np.linspace(-AX, AX, 61):
    for gy in np.linspace(-AY, AY, 41):
        if (gx / AX) ** 2 + (gy / AY) ** 2 <= 1:
            assert any(np.linalg.norm(np.array([gx, gy]) - y) < R for y in YS)
ALT = ("An oval region K on the left, with three marked points y_1, y_2, y_3 in it; three dashed circles U_1, U_2, "
       "U_3 about these points together cover the oval. On the right a point x, with three circles V_1, V_2, V_3 that "
       "each hold x and stay away from the matching circle U_i. The common part of the three circles V_i is shaded "
       "round x.")


def common(n=240):
    pts = []
    for t in np.linspace(0, 2 * math.pi, n, endpoint=False):
        d = np.array([math.cos(t), math.sin(t)])
        best = math.inf
        for c, r in VS:
            w = X0 - c
            b = w @ d
            best = min(best, -b + math.sqrt(b * b - (w @ w - r * r)))
        pts.append(tuple(X0 + best * d))
    return pts


@figure("g1-tcpt-separate", size=(FULL * 0.8, 2.2), alt=ALT)
def separate(c):
    c.view(-1.9, 5.0, -1.75, 2.15)
    ts = np.linspace(0, 2 * math.pi, 120, endpoint=False)
    c.region([(AX * math.cos(t), AY * math.sin(t)) for t in ts], color="accent", k=0.8, edge="accent")
    # K sits just left of the ellipse, where no dashed circle passes
    c.label((-AX - 0.2, 0.0), "K", pos="center", size="footnotesize", color="accent")
    for k, y in enumerate(YS):
        c.circle(tuple(y), R, color="ink", width=0.6, dash="dashed")
        c.point(tuple(y), r=1.4)
        # the U_2 circle passes just left of y_1, so its label goes above right
        c.label(tuple(y), "y_%d" % (k + 1), pos="above right" if k == 0 else "above", size="scriptsize", gap=2)
    c.label((-0.75, 0.95), "U_1", pos="above", size="scriptsize", gap=2)
    c.label((0.05, -1.0), "U_2", pos="below", size="scriptsize", gap=2)
    c.label((0.8, 0.95), "U_3", pos="above", size="scriptsize", gap=2)
    c.region(common(), color="muted", k=0.6)
    for k, (ctr, r) in enumerate(VS):
        c.circle(tuple(ctr), r, color="muted", width=0.7)
    c.label(tuple(VS[0][0] + np.array([0, VS[0][1]])), "V_1", pos="above", size="scriptsize", gap=2)
    c.label(tuple(VS[1][0] + np.array([0, -VS[1][1]])), "V_2", pos="below", size="scriptsize", gap=2)
    c.label(tuple(VS[2][0] + np.array([VS[2][1], 0])), "V_3", pos="right", size="scriptsize", gap=2)
    c.point(tuple(X0), "x", pos="above left", r=1.6)
