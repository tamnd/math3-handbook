"""G4, Chapter 2, fig:tgt-coordinate-change.

The unit sphere seen from the azimuth 30 degrees, with the point p of longitude pi/4 and latitude pi/6. Through p
pass the grid lines of two charts: the meridian and the parallel of the chart of longitude theta and latitude phi, and
the two circles phi_N^{-1}(u0 + t e_i) of the stereographic chart, with u0 = phi_N(p). At p the coordinate vectors
d/dtheta, d/dphi and d/du^1, d/du^2 are drawn at their true lengths cos(pi/6), 1 and 2/(1 + |u0|^2) = 1/2.

The program checks the lengths, and the change of basis rule: d/dtheta = sum_j (du^j/dtheta) d/du^j, where the
partial derivatives of the transition map (theta, phi) -> phi_N(sphere(theta, phi)) come from central differences.
"""

import math

import numpy as np

from g4kit import Scene, grid, partials, sphere, stereo_north, stereo_north_inv
from mhb.figlib import FULL, figure

TH, PH = math.pi / 4, math.pi / 6
P = sphere(TH, PH)
U0 = stereo_north(P)
D_TH, D_PH = partials(sphere, TH, PH)
D_U1, D_U2 = partials(lambda x, y: stereo_north_inv((x, y)), *U0)
assert abs(np.linalg.norm(D_TH) - math.cos(PH)) < 1e-8 and abs(np.linalg.norm(D_PH) - 1) < 1e-8
assert abs(np.linalg.norm(D_U1) - 0.5) < 1e-8 and abs(np.linalg.norm(D_U2) - 0.5) < 1e-8
tau = partials(lambda x, y: np.array([*stereo_north(sphere(x, y)), 0.0]), TH, PH)
for d, col in ((D_TH, tau[0]), (D_PH, tau[1])):
    assert np.allclose(d, col[0] * D_U1 + col[1] * D_U2, atol=1e-6)

S = grid(sphere, 0, 2 * math.pi, -math.pi / 2, math.pi / 2, 36, 18)
ALT = ("A shaded sphere with a point p in the upper front. Through p pass a meridian and a parallel, and two other "
       "circles that come from the stereographic chart. At p four arrows: d by d theta along the parallel, d by d "
       "phi along the meridian, and the two shorter arrows d by d u 1 and d by d u 2 along the other circles.")


@figure("g4-tgt-coordinate-change", size=(FULL * 0.8, 2.8), view=(30, 25), alt=ALT)
def coordinate_change(a):
    s = Scene(a)
    s.surface(S, color="series4", edge="series4", width=0.05, k=(0.3, 0.85))
    s.curve([sphere(TH, t) for t in np.linspace(-math.pi / 2, math.pi / 2, 121)], color="series1", width=0.8, bias=0.2)
    s.curve([sphere(t, PH) for t in np.linspace(0, 2 * math.pi, 181)], color="series1", width=0.8, bias=0.2)
    for e in np.eye(2):
        s.curve([stereo_north_inv(U0 + t * e) for t in np.linspace(-6, 6, 241)], color="series2", width=0.8, bias=0.2)
    s.draw()
    s = Scene(a)
    for d, col in ((D_TH, "series1"), (D_PH, "series1"), (D_U1, "series2"), (D_U2, "series2")):
        s.arrow(P, P + d, color=col, width=1.1)
    s.dot(P, r=0.03)
    s.draw()
    a.label(P, "p", pos=-118, gap=7, halo=True)
    a.label(P + D_TH, r"\partial/\partial\theta", pos="right", color="series1", size="footnotesize")
    a.label(P + D_PH, r"\partial/\partial\phi", pos="above", color="series1", size="footnotesize")
    a.label(P + D_U1, r"\partial/\partial u^1", pos="left", color="series2", size="footnotesize", halo=True)
    a.label(P + D_U2, r"\partial/\partial u^2", pos="right", color="series2", size="footnotesize", halo=True)
