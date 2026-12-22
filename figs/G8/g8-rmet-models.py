"""G8, Chapter 1, fig:rmet-models.

The same three geodesics in the three models of the hyperbolic plane. In the half-plane they are the line x = 0
(solid), the half-circle of radius 1 about 0 (dashed) and the half-circle of radius 1 about 2, from 1 to 3 (dotted). In
the disc they are the images under kappa(p) = -e + 2(p + e)/|p + e|^2 with e = (0, 1): the vertical diameter, the horizontal diameter
and the arc between (1, 0) and (0.6, -0.8). On the hyperboloid they are the images of these under the inverse of the
projection from (0, 0, -1), and each lies in a plane through 0.

The program checks that the points of each curve on the hyperboloid lie in one plane through 0, and that kappa maps the
arc to the half-circle.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure
from rmetkit import Scene, grid, kappa, sheet

CUT = 0.995
TH = np.linspace(0.02, math.pi - 0.02, 401)
HALF = [[(0.0, y) for y in np.geomspace(0.01, 100, 401)], [(math.cos(t), math.sin(t)) for t in TH],
        [(2 + math.cos(t), math.sin(t)) for t in TH]]
DISC = [[kappa(p) for p in c] for c in HALF]
assert np.allclose(kappa((1, 0)), (1, 0)) and np.allclose(kappa((3, 0)), (0.6, -0.8))
assert max(abs(p[0]) for p in DISC[0]) < 1e-12 and max(abs(p[1]) for p in DISC[1]) < 1e-12
RMAX = 1.55
SHEET = []
for c in DISC:
    X = np.array([sheet(p) for p in c])
    X = X / np.linalg.norm(X, axis=1)[:, None]
    assert np.linalg.svd(X)[1][2] < 1e-9
    SHEET.append([sheet(p) for p in c if math.hypot(*p) <= math.tanh(RMAX / 2) + 1e-9])
P = sheet(kappa((0, 1)))
assert np.allclose(P, (0, 0, 1))
STYLE = [("series1", "solid"), ("series2", "dashed"), ("series3", "densely dotted")]
ALT = ("Three panels with the same three curves, one solid, one dashed and one dotted. On a bowl the first two cross "
       "at the bottom and the third lies at the side. In a disc the first two are diameters that cross at the centre, "
       "and the third is an arc that meets the circle at a right angle. In the half-plane they are a vertical line, a "
       "half-circle and a second half-circle that starts where the first ends.")


@figure("g8-rmet-models", size=(FULL, 2.0), panels=3, ratios=(1.15, 0.95, 1.5), share=False, view=(-65, 24), alt=ALT)
def models(a, b, c):
    s = Scene(a)
    s.surface(grid(lambda t, r: (math.sinh(r) * math.cos(t), math.sinh(r) * math.sin(t), math.cosh(r)), 0,
                   2 * math.pi, 0, RMAX, 36, 12), color="muted", edge="muted", width=0.04, k=(0.75, 0.94), opacity=0.55)
    s.draw()
    for pts, (col, dash) in zip(SHEET, STYLE):
        a.path(pts, color=col, dash=dash, width=1.1)
    a.point(P, r=1.4)
    b.camera = None
    b.circle((0, 0), 1, color="muted", width=0.6)
    for pts, (col, dash) in zip(DISC, STYLE):
        b.path(pts, color=col, dash=dash, width=1.1)
    b.point((0, 0), r=1.4)
    c.camera = None
    c.path([(-1.4, 0), (3.4, 0)], color="muted", width=0.6)
    for pts, (col, dash) in zip(HALF, STYLE):
        c.path([p for p in pts if p[1] <= 2.4], color=col, dash=dash, width=1.1)
    c.point((0, 1), r=1.4)
    for x in (-1, 1, 3):
        c.tick((x, 0))
        c.label((x, 0), str(x), pos="below", size="footnotesize", gap=2.6)
