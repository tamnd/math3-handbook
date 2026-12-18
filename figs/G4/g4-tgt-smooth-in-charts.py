"""G4, Chapter 2, fig:tgt-smooth-in-charts.

Four panels. (a) A patch U of S^2 about the point p = R^{-1/2} e, where e is the direction of the eye and R^{1/2} the
rotation by pi/6 about the x-axis, with a grid of meridians and parallels. So p and F(p) both face the eye. (b) Its image under the stereographic chart phi_N(x, y, z) = (x, y)/(1 - z). (c) The image of
that grid under the local representative phi_N o F o phi_N^{-1}, for the rotation F by pi/3 about the x-axis. (d) The
image F(U) on the sphere.

The program checks that the local representative agrees with the closed form u -> phi_N(R phi_N^{-1}(u)), that its
Jacobian matrix by central differences has a positive determinant on the grid (F keeps the orientation of the chart),
and that phi_N o phi_N^{-1} is the identity there.
"""

import math

import numpy as np

from g4kit import Scene, grid, rotation, sphere, stereo_north, stereo_north_inv
from mhb.figlib import FULL, figure

R = rotation(np.array([1.0, 0.0, 0.0]), math.pi / 3)
AZ, EL = math.radians(-55), math.radians(22)
P0 = rotation(np.array([1.0, 0.0, 0.0]), -math.pi / 6) @ sphere(AZ, EL)
LON, LAT = math.atan2(P0[1], P0[0]), math.asin(P0[2])
LONS = np.linspace(LON - 0.4, LON + 0.4, 5)
LATS = np.linspace(LAT - 0.3, LAT + 0.3, 5)
assert np.allclose(sphere(LON, LAT), P0, atol=1e-12)
assert P0 @ sphere(AZ, EL) > 0.8 and (R @ P0) @ sphere(AZ, EL) > 0.8


def fhat(u):
    return stereo_north(R @ stereo_north_inv(u))


for lo in LONS:
    for la in LATS:
        q = sphere(lo, la)
        u = stereo_north(q)
        assert np.allclose(stereo_north_inv(u), q, atol=1e-12)
        h = 1e-6
        J = np.column_stack([(fhat(u + h * e) - fhat(u - h * e)) / (2 * h) for e in np.eye(2)])
        assert np.linalg.det(J) > 0
        assert np.allclose(fhat(u), stereo_north(R @ q), atol=1e-12)

S = grid(sphere, 0, 2 * math.pi, -math.pi / 2, math.pi / 2, 36, 18)
T = np.linspace(0, 1, 30)


def lines():
    """The grid of U: meridians then parallels, as lists of points of the sphere."""
    out = [[sphere(lo, LATS[0] + t * (LATS[-1] - LATS[0])) for t in T] for lo in LONS]
    out += [[sphere(LONS[0] + t * (LONS[-1] - LONS[0]), la) for t in T] for la in LATS]
    return out


ALT = ("Four panels in a row. A sphere with a small curved grid patch marked U and a point p. The same grid flattened "
       "into the plane by the stereographic chart. The grid moved and bent in the plane by the local representative "
       "F hat. A sphere with the rotated patch F of U.")


@figure("g4-tgt-smooth-in-charts", size=(FULL, 1.8), panels=4, view=(-55, 22), share=False, alt=ALT)
def smooth_in_charts(a, b, c, d):
    p = sphere(LON, LAT)
    for ax, M, name in ((a, np.eye(3), "U"), (d, R, "F(U)")):
        s = Scene(ax)
        s.surface(S, color="series4", edge="series4", width=0.05, k=(0.3, 0.85))
        for ln in lines():
            s.curve([M @ q for q in ln], color="series1", width=0.6, bias=0.06)
        s.dot(M @ p, r=0.035)
        s.draw()
        ax.label(1.05 * (M @ sphere(LON + 0.4, LAT - 0.3)), name, pos="below right", color="series1", gap=6, halo=True)
        ax.label((0, 0, -1.05), "S^2", pos="below")
    a.label(sphere(LON - 0.42, LAT), "p", pos="left")
    d.label(R @ sphere(LON - 0.42, LAT), "F(p)", pos="left", gap=9, halo=True)
    for ax, M in ((b, np.eye(3)), (c, R)):
        for ln in lines():
            ax.path([stereo_north(M @ q) for q in ln], color="series1", width=0.6)
        ax.point(stereo_north(M @ p))
    for ax, M, name in ((b, np.eye(3), r"\varphi_N(U)"), (c, R, r"\hat F(\varphi_N(U))")):
        pts = np.array([stereo_north(M @ q) for ln in lines() for q in ln])
        ax.label((pts[:, 0].mean(), pts[:, 1].min()), name, pos="below")
