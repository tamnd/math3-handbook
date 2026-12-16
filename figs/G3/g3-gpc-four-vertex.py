"""G3, Chapter 2, fig:gpc-four-vertex.

The ellipse (2 cos t, sin t) and the limacon r = 1/2 + cos t, each beside the graph of its signed curvature against
t on [0, 2 pi]. The ellipse has kappa_s = 2/(4 sin^2 t + cos^2 t)^(3/2), with the largest value 2 at t = 0, pi and
the smallest value 1/4 at t = pi/2, 3 pi/2. The limacon has kappa_s = (r^2 + 2 r'^2 - r r'')/(r^2 + r'^2)^(3/2), with
the smallest value 10/9 at t = 0 and the largest value 6 at t = pi, on the inner loop.

The method: the program checks the closed forms against g3kit.plane_kappa, checks the four extreme values, and counts
the sign changes of d kappa_s/dt on a grid of 4000 points: 4 for the ellipse and 2 for the limacon. These are the
vertices that the figure marks. It also checks that kappa_s > 0 on the limacon and that its rotation index is 2.
"""

import math

import numpy as np

from g3kit import plane_kappa, rotation_index
from mhb.figlib import FULL, figure


def ellipse(t):
    return np.array([2 * math.cos(t), math.sin(t)])


def k_ellipse(t):
    return 2 / (4 * math.sin(t) ** 2 + math.cos(t) ** 2) ** 1.5


def limacon(t):
    r = 0.5 + math.cos(t)
    return np.array([r * math.cos(t), r * math.sin(t)])


def k_limacon(t):
    r, r1, r2 = 0.5 + math.cos(t), -math.sin(t), -math.cos(t)
    return (r * r + 2 * r1 * r1 - r * r2) / (r * r + r1 * r1) ** 1.5


TS = np.linspace(0, 2 * math.pi, 4001)[:-1]


def vertices(k):
    """The grid points where d kappa/dt changes sign (cyclically)."""
    ks = np.array([k(t) for t in TS])
    d = np.roll(ks, -1) - ks
    return [TS[(i + 1) % len(TS)] for i in range(len(TS)) if d[i] * d[(i + 1) % len(TS)] < 0]


for g, k in ((ellipse, k_ellipse), (limacon, k_limacon)):
    for t in TS[::97]:
        assert abs(plane_kappa(g, t) - k(t)) < 1e-4 * max(1.0, k(t))
assert abs(k_ellipse(0) - 2) < 1e-12 and abs(k_ellipse(math.pi / 2) - 0.25) < 1e-12
assert abs(k_limacon(0) - 10 / 9) < 1e-12 and abs(k_limacon(math.pi) - 6) < 1e-12
VE, VL = vertices(k_ellipse), vertices(k_limacon)
assert len(VE) == 4 and len(VL) == 2
assert min(k_limacon(t) for t in TS) > 0 and abs(rotation_index(limacon, 0, 2 * math.pi) - 2) < 1e-9
SX = 0.42                  # page units per unit of t
SE, SL = 0.75, 0.25         # page units per unit of kappa_s
TICKS = [math.pi * SX, 2 * math.pi * SX]
ALT = ("Four panels in a row. An ellipse with dots at the ends of its two axes; the graph of its curvature, a wave "
       "between 1/4 and 2 with two high and two low points marked. A limacon with a small inner loop and dots at "
       "the points where its axis of symmetry meets it; the graph of its curvature, low near the ends and with one "
       "tall peak at 6 in the middle.")


@figure("g3-gpc-four-vertex", size=(FULL, 2.2), panels=4, share=False, ratios=(1.15, 1, 0.75, 1), alt=ALT)
def four_vertex(a, b, c, d):
    a.path([ellipse(t) for t in TS[::10]], color="ink", width=1.1, closed=True)
    for t in VE:
        a.point(ellipse(t), r=1.4, color="accent")
    b.axes(0, 2 * math.pi * SX, 0, 2.2 * SE, xlabel="t", ylabel=r"\kappa_s", xticks=TICKS,
           xticklabels=[r"\pi", r"2\pi"], yticks=[0.25 * SE, 2 * SE], yticklabels=[r"\tfrac14", "2"])
    b.path([(t * SX, k_ellipse(t) * SE) for t in TS[::10]] + [(2 * math.pi * SX, 2 * SE)], color="ink", width=1.0)
    for t in VE + [2 * math.pi]:
        b.point((t * SX, k_ellipse(t) * SE), r=1.4, color="accent")
    c.path([limacon(t) for t in TS[::10]], color="ink", width=1.1, closed=True)
    for t in VL:
        c.point(limacon(t), r=1.4, color="accent")
    d.axes(0, 2 * math.pi * SX, 0, 6.3 * SL, xlabel="t", ylabel=r"\kappa_s", xticks=TICKS,
           xticklabels=[r"\pi", r"2\pi"], yticks=[10 / 9 * SL, 6 * SL], yticklabels=[r"\tfrac{10}{9}", "6"])
    d.path([(t * SX, k_limacon(t) * SL) for t in TS[::5]] + [(2 * math.pi * SX, 10 / 9 * SL)], color="ink", width=1.0)
    for t in VL + [2 * math.pi]:
        d.point((t * SX, k_limacon(t) * SL), r=1.4, color="accent")
