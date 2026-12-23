"""P8, Chapter 3, fig:cms-opening. Random points of the sphere S^(n-1) and the zone |x_1| <= 1/10, for four n.

A point is drawn at (s sqrt(1 - x_1^2), x_1) with a random sign s, so all points are on the unit circle. The measure
of the zone is computed from the density (1 - x^2)^((n-3)/2) of x_1, and the program checks the four values of the
caption.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure, tint

DIMS = (3, 30, 100, 1000)
EPS = 0.1
SIZE = 200


def zone(n):
    x = (np.arange(200000) + 0.5) / 200000
    w = np.exp((n - 3) / 2 * np.log1p(-x * x))
    return float(w[x < EPS].sum() / w.sum())


for n, value in zip(DIMS, (0.100, 0.408, 0.680, 0.998)):
    assert math.isclose(zone(n), value, abs_tol=6e-4)

rng = np.random.default_rng(11)
POINTS = {}
for n in DIMS:
    x = rng.standard_normal((SIZE, n))
    height = x[:, 0] / np.linalg.norm(x, axis=1)
    POINTS[n] = np.stack([rng.choice([-1.0, 1.0], SIZE) * np.sqrt(1 - height**2), height], axis=1)
T = math.asin(EPS)
ARC = np.linspace(-T, T, 9)
BAND = [(math.cos(t), math.sin(t)) for t in ARC] + [(-math.cos(t), math.sin(t)) for t in ARC[::-1]]

ALT = ("Four unit circles with a thin horizontal band around the middle. For n = 3 the 200 points are on the whole "
       "circle. For n = 30 and 100 they are nearer to the band, on the left and on the right. For n = 1000 almost "
       "all points are inside the band.")


@figure("p8-cms-opening", size=(FULL, 1.5), panels=4, alt=ALT)
def opening(a, b, c, d):
    for p, n, name in zip((a, b, c, d), DIMS, ("3", "30", "100", r"1{,}000")):
        p.view(-1.12, 1.12, -1.12, 1.12)
        p.polygon(BAND, fill=tint("accent", 0.7), color="muted", width=0.3)
        p.circle((0, 0), 1, color="muted", width=0.5)
        for q in POINTS[n]:
            p.point(tuple(q), color="accent", r=0.8)
        p.caption = f"$n = {name}$"
