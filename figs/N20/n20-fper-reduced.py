"""N20, Chapter 6, fig:fper-reduced. The mean of the outer normals in a small disc at a smooth point, a corner and a cusp.

The sets are {y < x^2 / 2}, {x < 0, y < 0} and {|y| < x^2, x > 0}, and the point is the origin. The means are integrals over the
part of the boundary in the disc of the radius RHO = 0.6. The program also checks the limits 1, sqrt(2)/2 and 0 at the radius 0.001.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure, tint

RHO = 0.6


def graph_mean(k, a, b, rho, n=40000):
    """Integral of the upper normal of y = k x^2 over a < x < b, |(x, k x^2)| < rho, and the length."""
    e = np.linspace(a * rho, b * rho, n + 1)
    x, dx = (e[1:] + e[:-1]) / 2, np.diff(e)
    on = np.hypot(x, k * x * x) < rho
    return np.array([(-2 * k * x * dx)[on].sum(), dx[on].sum()]), (np.sqrt(1 + 4 * k * k * x * x) * dx)[on].sum()


def means(rho):
    v, l = graph_mean(0.5, -1, 1, rho)
    smooth = v / l
    corner = np.array([1, 1]) / 2
    v, l = graph_mean(1.0, 0, 1, rho)
    cusp = np.array([v[0], 0]) / l
    return smooth, corner, cusp


SMALL = [np.linalg.norm(m) for m in means(0.001)]
assert abs(SMALL[0] - 1) < 1e-5 and abs(SMALL[1] - math.sqrt(2) / 2) < 1e-12 and SMALL[2] < 2e-3
MEAN = means(RHO)
LEN = [float(np.linalg.norm(m)) for m in MEAN]
assert abs(MEAN[0][0]) < 1e-9 and LEN[0] > 0.93 and LEN[2] < RHO, LEN
ALT = ("Three panels, each with a set and a disc around a boundary point. In (a) the boundary is smooth, and the arrow of the mean "
       "normal is nearly as long as a unit normal. In (b) the set has a corner of 90 degrees, and the arrow bisects the outer angle and "
       "is shorter. In (c) the set is a thin cusp that opens to the right, and the arrow is short and points to the left.")


@figure("n20-fper-reduced", size=(FULL * 0.95, 2.0), panels=3, share=True, alt=ALT)
def draw(a, b, c):
    x = np.linspace(-1, 1, 41)
    a.region(np.vstack([np.stack([x, x * x / 2], axis=1), [(1, -0.8), (-1, -0.8)]]), color="accent", k=0.85)
    a.path(np.stack([x, x * x / 2], axis=1), color="accent", width=1.3)
    b.region([(-1, -0.8), (0, -0.8), (0, 0), (-1, 0)], color="accent", k=0.85)
    b.path([(0, -0.8), (0, 0), (-1, 0)], color="accent", width=1.3)
    x = np.linspace(0, 1, 41)
    up = np.stack([x, x * x], axis=1)
    c.region(np.vstack([up, up[::-1] * (1, -1)]), color="accent", k=0.85)
    c.path(up, color="accent", width=1.3)
    c.path(up * (1, -1), color="accent", width=1.3)
    for panel, m, l in zip((a, b, c), MEAN, LEN):
        panel.view(-1, 1, -1, 1.05)
        panel.circle((0, 0), RHO, color="muted", width=0.7, dash="dashed")
        panel.vector((0, 0), m, color="ink", width=1.3)
        panel.point((0, 0))
        panel.caption = f"length {l:.3f}"
