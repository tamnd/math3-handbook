"""G4, Chapter 6, fig:vbd-clutching.

Two panels. (a) The unit sphere with the equator, and at twelve points p = (cos theta, sin theta, 0) of it the
coordinate vector d/du^1 of the chart phi_N (blue) and of the chart phi_S (orange), the derivatives in u^1 of the
inverse charts phi_N^{-1}(u) = (2u, |u|^2 - 1)/(|u|^2 + 1) and phi_S^{-1}(u) = (2u, 1 - |u|^2)/(|u|^2 + 1) at
u = (cos theta, sin theta). (b) The unit circle, and at the point (cos theta, sin theta) for twelve values of theta
the first column (-cos 2 theta, -sin 2 theta) of c_{TS^2}(theta) of @eq:vbd-ts2-clutching as an arrow.

The program checks that the two coordinate frames at each point differ by the matrix c_{TS^2}(theta)
(d/du^j for phi_N is the sum over i of c_ij d/du^i for phi_S), and that the first column winds twice round 0, by
adding up the changes of its angle at 720 steps.
"""

import math

import numpy as np

from g4kit import Scene, grid, sphere
from mhb.figlib import FULL, figure


def inv_n(u):
    s = u @ u
    return np.array([2 * u[0], 2 * u[1], s - 1]) / (s + 1)


def inv_s(u):
    s = u @ u
    return np.array([2 * u[0], 2 * u[1], 1 - s]) / (s + 1)


def coord(f, u, i, h=1e-6):
    e = np.zeros(2)
    e[i] = h
    return (f(u + e) - f(u - e)) / (2 * h)


def clutch(th):
    return np.array([[-math.cos(2 * th), -math.sin(2 * th)], [-math.sin(2 * th), math.cos(2 * th)]])


DATA = []
for th in np.linspace(0, 2 * math.pi, 12, endpoint=False):
    u = np.array([math.cos(th), math.sin(th)])
    assert np.allclose(inv_n(u), inv_s(u))
    dn = [coord(inv_n, u, i) for i in range(2)]
    ds = [coord(inv_s, u, i) for i in range(2)]
    c = clutch(th)
    assert np.allclose(c, np.eye(2) - 2 * np.outer(u, u))
    for j in range(2):
        assert np.allclose(dn[j], c[0, j] * ds[0] + c[1, j] * ds[1], atol=1e-8)
    DATA.append((inv_n(u), dn[0], ds[0]))
ANG = [math.atan2(-math.sin(2 * t), -math.cos(2 * t)) for t in np.linspace(0, 2 * math.pi, 721)]
TURN = sum((b - a + math.pi) % (2 * math.pi) - math.pi for a, b in zip(ANG[:-1], ANG[1:]))
assert abs(TURN / (2 * math.pi) - 2) < 1e-9
S = grid(sphere, 0, 2 * math.pi, -math.pi / 2, math.pi / 2, 36, 18)
ALT = ("Two panels. On the left, a sphere with its equator and, at twelve points of the equator, a blue arrow and an "
       "orange arrow; both lie along the sphere and point up and down along it in opposite ways at most points. On the "
       "right, a circle with an arrow at each of twelve points; going once round the circle, the arrows turn round "
       "twice.")


@figure("g4-vbd-clutching", size=(FULL, 2.3), panels=2, view=(-60, 22), share=False, alt=ALT)
def clutching(a, b):
    s = Scene(a)
    s.surface(S, color="series4", edge="series4", width=0.05, k=(0.4, 0.9))
    s.curve([sphere(t, 0) * 1.005 for t in np.linspace(0, 2 * math.pi, 241)], color="ink", width=0.7)
    for p, vn, vs in DATA:
        s.arrow(p * 1.01, p * 1.01 + 0.4 * vn, color="series1", width=0.8)
        s.arrow(p * 1.01, p * 1.01 + 0.4 * vs, color="series2", width=0.8)
    s.draw()
    a.label((0, 0, 1.0), "N", pos="above", size="footnotesize", halo=True)
    a.label((0, 0, -1.0), "S", pos="below", size="footnotesize", halo=True)
    b.view(-1.5, 1.5, -1.5, 1.5)
    b.circle((0, 0), 1.0, color="ink", width=0.6)
    for th in np.linspace(0, 2 * math.pi, 12, endpoint=False):
        p = np.array([math.cos(th), math.sin(th)])
        b.arrow(p, p + 0.35 * clutch(th)[:, 0], color="series1", width=0.8)
        b.point(p, r=1.2)
