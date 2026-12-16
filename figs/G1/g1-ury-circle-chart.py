"""G1, Chapter 7, fig:ury-circle-chart. The circle covered by two charts and embedded by its partition of unity.

A point of the circle is e^{i t} with t in (-pi, pi]. The charts are U_1 = {|t| < 3pi/4} with h_1(t) = t, and
U_2 = {|t - pi| < 3pi/4} (t - pi taken in (-pi, pi]) with h_2(t) = t - pi. The bumps are psi(s) = (1 - (s/0.7pi)^2)^2
for |s| <= 0.7 pi, psi_1(t) = psi(t), psi_2(t) = psi(t - pi), with supports inside U_1 and U_2, and
phi_i = psi_i / (psi_1 + psi_2). The proof of thm:ury-manifold-embedding maps the circle by
F = (phi_1, phi_2, phi_1 h_1, phi_2 h_2) into R^4. Since phi_2 = 1 - phi_1, the coordinates (phi_1 h_1, phi_2 h_2, phi_1)
already give an injective map into R^3; panel (c) draws its image. The program checks on 2000 points that
phi_1 + phi_2 = 1, that phi_i h_i is 0 off the support of psi_i, and that points of the image at parameters at
least 0.3 apart are at distance more than 0.25, so the closed curve does not meet itself.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure
from mhb.figlib.space import Camera

P = math.pi


def wrap(t):
    return (t + P) % (2 * P) - P


def psi(s):
    s = wrap(s) / (0.7 * P)
    return (1 - s * s) ** 2 if abs(s) <= 1 else 0.0


def phis(t):
    p1, p2 = psi(t), psi(t - P)
    return p1 / (p1 + p2), p2 / (p1 + p2)


def F(t):
    f1, f2 = phis(t)
    return (f1 * wrap(t), f2 * wrap(t - P), f1)


TS = [-P + 2 * P * k / 2000 for k in range(2000)]
IMG = np.array([F(t) for t in TS])
assert all(abs(sum(phis(t)) - 1) < 1e-12 for t in TS)
assert all(F(t)[0] == 0 for t in TS if abs(wrap(t)) > 0.7 * P)
assert all(F(t)[1] == 0 for t in TS if abs(wrap(t - P)) > 0.7 * P)
_D = np.linalg.norm(IMG[:, None, :] - IMG[None, :, :], axis=2)
_I = np.arange(2000)
_G = np.minimum(abs(_I[:, None] - _I[None, :]), 2000 - abs(_I[:, None] - _I[None, :]))
assert _D[_G * 2 * P / 2000 >= 0.3].min() > 0.25
ALT = ("Three panels. Left: a circle with two coloured arcs outside it, one covering all but the left part of the "
       "circle and one covering all but the right part; they overlap at the top and the bottom. Middle: two curves "
       "over the angle from minus pi to pi that add up to one: the first is one near the angle 0 and the second is one "
       "near plus and minus pi. Right: in a box of three axes, a closed curve in space, the image of the circle, "
       "which does not cross itself. A dot marks the image of the point t = 0.")


@figure("g1-ury-circle-chart", size=(FULL, 1.9), panels=3, share=False, alt=ALT)
def chart(a, b, c):
    a.view(-1.6, 1.6, -1.6, 1.6)
    a.circle((0, 0), 1.0, color="ink", width=0.8)
    for r, t0, t1, col, name, at in ((1.18, -0.75 * P, 0.75 * P, "series1", "U_1", 0.0),
                                     (1.36, 0.25 * P, 1.75 * P, "series2", "U_2", P)):
        a.arc((0, 0), r, math.degrees(t0), math.degrees(t1), color=col, width=1.4)
        a.label((r * math.cos(at), r * math.sin(at)), name, pos="right" if at == 0 else "left", size="scriptsize",
                color=col, gap=1.5)
    a.point((1, 0), "t = 0", pos="left", r=1.3)
    b.axes(-P, P, 0, 1.0, xlabel="t", ylabel="", xticks=(-P, 0, P), xticklabels=(r"-\pi", "0", r"\pi"),
           yticks=(1,), origin=(-P, 0), zero="", over=0.3)
    ts = [-P + 2 * P * k / 400 for k in range(401)]
    b.curve([(t, phis(t)[0]) for t in ts], color="series1", width=1.0)
    b.curve([(t, phis(t)[1]) for t in ts], color="series2", width=1.0)
    b.label((0, 1.0), r"\varphi_1", pos="above", size="scriptsize", color="series1")
    b.label((-P + 0.35, 1.0), r"\varphi_2", pos="above", size="scriptsize", color="series2")
    c.camera = Camera(30, 20)
    c.axes3(length=(1.5, 1.5, 1.3), labels=(r"\varphi_1 h_1", r"\varphi_2 h_2", r"\varphi_1"))
    c.path(list(IMG) + [IMG[0]], color="ink", width=1.0)
    c.point(F(0.0), r=1.3)
