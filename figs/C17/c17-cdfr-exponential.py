"""C17, Chapter 9, fig:cdfr-exponential. The exponential cone cut by the plane y + z = 1.

On the plane y + z = 1 we use the coordinates (x, y), with z = 1 - y. A point with 0 < y < 1 is in K_exp exactly when
x <= g(y) = y log((1 - y) / y); with y = 0 the points of F_2 give the ray x <= 0. The ray R_s meets the plane at
(s, 1) / (1 + e^s), and the vector (-1, s - 1, e^{-s}) of K_exp^* exposes R_s: the program checks that it is >= 0
on samples of the cut and is 0 at the point of R_s only. The slope dx/dy = log((1 - y) / y) - 1 / (1 - y) of the
boundary grows without bound as y -> 0, so the boundary is tangent to y = 0 at the point 0 of R_2, and the only
supporting line there is y = 0. A plane through 0 with normal (u, v, w) in K_exp^* contains R_2 only if w = 0, and
then u = 0 (u < 0 needs w > 0), so it is the plane y = 0, which contains all of F_2.
"""

import math

import numpy as np

from mhb.figlib import figure


def g(y):
    return y * math.log((1 - y) / y)


def in_dual(u, v, w):
    if u == 0:
        return v >= 0 and w >= 0
    return u < 0 and -u * math.exp(v / u) <= math.e * w + 1e-12


X0 = -3.0
YS = [y for y in np.concatenate([np.geomspace(1e-6, 0.05, 60), np.linspace(0.06, 0.999, 240)]) if g(y) >= X0]
EDGE = [(0.0, 0.0)] + [(g(y), y) for y in YS]
CUT = [(x, y) for y in np.linspace(1e-4, YS[-1], 60) for x in np.linspace(X0, g(y), 25)]
CUT += [(x, 0.0) for x in np.linspace(X0, 0, 25)]
S = -1.0
PT = (S / (1 + math.exp(S)), 1 / (1 + math.exp(S)))
N = (-1.0, S - 1, math.exp(-S))
assert in_dual(*N) and abs(PT[0] - g(PT[1])) < 1e-12


def val(q):
    x, y = q
    return N[0] * x + N[1] * y + N[2] * (1 - y)


assert abs(val(PT)) < 1e-12 and min(val(q) for q in CUT) >= -1e-9
assert all(val(q) > 1e-6 for q in CUT if math.dist(q, PT) > 0.05)
slopes = [math.log((1 - y) / y) - 1 / (1 - y) for y in (1e-2, 1e-4, 1e-8)]
assert slopes[0] < slopes[1] < slopes[2] and slopes[2] > 15
for v in (0.0, 1.0):
    assert not in_dual(-1.0, v, 0.0) and in_dual(0.0, 1.0, 0.0)


def tangent(x):
    # the line val = 0, solved for y
    return (N[0] * x + N[2]) / (N[2] - N[1])


ALT = ("Axes x across and y up, in the plane y + z = 1. The shaded region lies to the left of a curve that starts "
       "at the origin, bulges a little to the right, and runs off to the left as y approaches 1. Its lower edge is "
       "the thick ray along the negative x axis, the cut of the face F_2. The origin, the cut of R_2, is a dot; the "
       "curve leaves it tangent to the x axis. A dashed line touches the curve at one other point, the cut of a ray "
       "R_s.")


@figure("c17-cdfr-exponential", size=(3.3, 2.2), alt=ALT)
def exponential(a):
    a.view(-3.2, 1.2, -0.35, 1.2)
    a.region(EDGE + [(X0, YS[-1]), (X0, 0.0)], color="accent")
    a.curve(EDGE, color="ink", width=0.8)
    a.axes(-3.0, 0.8, -0.2, 1.0, xlabel="x", ylabel="y", xticks=(-2, -1), yticks=(1,), over=0.2, halo=True)
    a.segment((X0, 0), (0, 0), color="accent", width=1.6)
    a.segment((-0.9, tangent(-0.9)), (0.9, tangent(0.9)), color="ink", width=0.6, dash="dashed")
    a.point(PT, color="ink", r=1.4)
    a.label(PT, "R_s", pos="above right", gap=2)
    a.point((0, 0), color="accent")
    a.label((0, 0), "R_2", pos="below right", gap=3)
    a.label((-2.5, 0), "F_2", pos="below", gap=4, color="accent")
    a.label((-1.5, 0.45), r"K_{\exp}", pos="center")
