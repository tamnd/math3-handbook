"""G3, Chapter 1, fig:scv-canonical.

The helix beta(s) = (cos(s/w), sin(s/w), s/w) with w = sqrt 2, where kappa = tau = 1/2, near beta(0), seen in its
Frenet frame at s = 0: the coordinates x, y, z of beta(s) - beta(0) along T, N and B, for -1.6 <= s <= 1.6. The
three panels are the projections on the osculating plane (x, y), the rectifying plane (x, z) and the normal plane
(y, z), solid, with the curves of the local canonical form dashed: y = kappa x^2/2, z = kappa tau x^3/6 and
z^2 = (2 tau^2/(9 kappa)) y^3. The vertical axis of the middle panel and both axes of the right panel are stretched,
and the tick labels give the true values.

The method: the program checks the frame at s = 0 and that the distance between the curve and the model is at most
a constant times |s|^4 in each projection.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

W = math.sqrt(2)
K = TAU = 0.5


def beta(s):
    return np.array([math.cos(s / W), math.sin(s / W), s / W])


T0 = np.array([0.0, 1.0, 1.0]) / W
N0 = np.array([-1.0, 0.0, 0.0])
B0 = np.cross(T0, N0)
assert np.allclose(B0, np.array([0.0, -1.0, 1.0]) / W)
SS = np.linspace(-1.6, 1.6, 161)
XYZ = np.array([[(beta(s) - beta(0)) @ e for e in (T0, N0, B0)] for s in SS])
for s, (x, y, z) in zip(SS, XYZ):
    assert abs(x - (s - K * K * s ** 3 / 6)) <= 0.02 * s ** 4 + 1e-12
    assert abs(y - K * s * s / 2) <= 0.02 * s ** 4 + 1e-12
    assert abs(z - K * TAU * s ** 3 / 6) <= 0.02 * s ** 4 + 1e-12
MODEL = np.array([(s, K * s * s / 2, K * TAU * s ** 3 / 6) for s in SS])
ALT = ("Three small plots. Left: a curve shaped like a parabola opening upward, close to a dashed parabola. "
       "Middle: an S-shaped curve close to a dashed cubic. Right: a curve with a sharp point at the origin, a cusp, "
       "close to a dashed cusp. In each plot the solid and the dashed curves agree near the origin and part "
       "slowly away from it.")


def panel(c, P, Q, sx, sy, xl, yl, xt, yt):
    c.axes(min(xt) - 0.25 * sx, max(xt) * sx + 0.15, min(yt) * sy - 0.2, max(yt) * sy + 0.1, xlabel=xl, ylabel=yl,
           xticks=[x * sx for x in xt], yticks=[y * sy for y in yt],
           xticklabels=[f"{x:g}" for x in xt], yticklabels=[f"{y:g}" for y in yt], halo=True)
    c.path([(sx * a, sy * b) for a, b in Q], color="muted", width=0.9, dash="dashed")
    c.path([(sx * a, sy * b) for a, b in P], color="accent", width=1.2)


@figure("g3-scv-canonical", size=(FULL, 1.9), panels=3, share=False, alt=ALT)
def canonical(a, b, c):
    panel(a, XYZ[:, [0, 1]], MODEL[:, [0, 1]], 1.0, 1.0, "x", "y", [-1, 1], [0.5])
    panel(b, XYZ[:, [0, 2]], MODEL[:, [0, 2]], 1.0, 6.0, "x", "z", [-1, 1], [-0.1, 0.1])
    keep = SS >= -1.6
    panel(c, XYZ[keep][:, [1, 2]], MODEL[keep][:, [1, 2]], 4.0, 6.0, "y", "z", [0.2, 0.4], [-0.1, 0.1])
    a.caption = "osculating plane"
    b.caption = "rectifying plane"
    c.caption = "normal plane"
