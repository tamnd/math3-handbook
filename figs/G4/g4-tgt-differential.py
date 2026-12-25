"""G4, Chapter 2, fig:tgt-differential.

Two panels. (a) The unit sphere with the curve gamma(t) = sphere(lon0 + 0.8 t, lat0 + 0.5 sin(1.5 t)) through the
point p = gamma(0) of longitude lon0 = -50 degrees and latitude lat0 = -25 degrees, the patch of the tangent plane at
p and the velocity gamma'(0). (b) The plane of the chart phi_N(x, y, z) = (x, y)/(1 - z), with the unit circle (the
image of the equator), the image curve phi_N o gamma and its velocity, which is d(phi_N)_p(gamma'(0)) by the chain
rule.

The program checks the chain rule numerically: the velocity of phi_N o gamma at 0 by central differences equals
the Jacobian matrix of phi_N, as a map on R^3 \\ {z = 1}, applied to gamma'(0).
"""

import math

import numpy as np

from g4kit import Scene, grid, patch, sphere, stereo_north, tangent_frame
from mhb.figlib import FULL, figure

LON, LAT = math.radians(-50), math.radians(-25)


def gamma(t):
    return sphere(LON + 0.8 * t, LAT + 0.5 * math.sin(1.5 * t))


H = 1e-6
P = gamma(0)
DG = (gamma(H) - gamma(-H)) / (2 * H)
DC = (stereo_north(gamma(H)) - stereo_north(gamma(-H))) / (2 * H)
J = np.column_stack([(stereo_north(P + H * e) - stereo_north(P - H * e)) / (2 * H) for e in np.eye(3)])
assert abs(DG @ P) < 1e-8
assert np.allclose(J @ DG, DC, atol=1e-7)

S = grid(sphere, 0, 2 * math.pi, -math.pi / 2, math.pi / 2, 36, 18)
TS = np.linspace(-1.0, 1.0, 101)
ALT = ("Two panels. On the left, a shaded sphere with a curve gamma through a point p in its lower front part, a "
       "flat square of the tangent plane at p, and an arrow along the curve at p. On the right, the plane of the "
       "stereographic chart with a dashed unit circle, the image curve, and the image arrow at the image point.")


@figure("g4-tgt-differential", size=(FULL, 2.4), panels=2, view=(-55, 22), share=False, alt=ALT)
def differential(a, b):
    s = Scene(a)
    s.surface(S, color="series4", edge="series4", width=0.05, k=(0.3, 0.85))
    s.curve([gamma(t) for t in TS], color="series1", width=1.0, bias=0.2)
    s.draw()
    e1, e2 = tangent_frame(P)
    s = Scene(a)
    s.surface(patch(P, e1, e2, 0.45, 1), color="muted", edge="muted", width=0.4, k=(0.75, 0.8), opacity=0.6)
    s.arrow(P, P + 0.5 * DG, color="series2", width=1.1)
    s.dot(P, r=0.03)
    s.draw()
    a.label(P, "p", pos="below right", gap=4, halo=True)
    a.label(P + 0.5 * DG, r"\gamma'(0)", pos="above", color="series2", halo=True)
    a.label(gamma(-1.0), r"\gamma", pos="left", color="series1", halo=True)
    b.circle((0, 0), 1, color="muted", width=0.5, dash="dashed")
    b.point((0, 0), hollow=True)
    C = [stereo_north(gamma(t)) for t in TS]
    b.path(C, color="series1", width=1.0)
    q = stereo_north(P)
    b.arrow(q, q + 0.5 * DC, color="series2", width=1.1)
    b.point(q)
    b.label(q, r"\varphi_N(p)", pos="below left", size="footnotesize")
    b.label(q + 0.5 * DC, r"d(\varphi_N)_p(\gamma'(0))", pos="right", color="series2", size="footnotesize", halo=True)
    b.label(C[0], r"\varphi_N \circ \gamma", pos="above left", color="series1", size="footnotesize")
