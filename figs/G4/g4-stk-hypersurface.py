"""G4, Chapter 9, fig:stk-hypersurface.

Two panels. (a) A bean-shaped surface of revolution about the y axis: the profile is the peanut curve
r = R(phi) = 1 - 0.6 cos(2 phi) in the (rho, y) half plane, rho = sqrt(x^2 + z^2) and phi = atan2(y, rho), so the
surface pinches at its waist y = 0. A point x inside the upper lobe and a ray from x that leaves the upper lobe,
enters the lower lobe and leaves it again: three crossings, so W(x) = 1. (b) The plane section z = 0, the peanut
curve, with three rays: from an outside point a ray that crosses the curve twice, from an inside point a ray that
crosses once, and from the same inside point a ray that crosses three times.

The program counts the crossings of each ray with the surface by the sign changes of g = r - R(phi) along it, on a
fine grid of the ray parameter, and checks the counts 3, 2, 1 and 3, that the starting points are inside or outside
as stated, and that no crossing is tangent (|g| changes sign with a slope bounded away from 0).
"""

import math

import numpy as np

from g4kit import Scene, grid
from mhb.figlib import FULL, figure


def R(phi):
    return 1 - 0.6 * math.cos(2 * phi)


def g(p):
    rho = math.hypot(p[0], p[2])
    return math.hypot(rho, p[1]) - R(math.atan2(p[1], rho))


def crossings(x, d, tmax=5.0, n=20000):
    ts = np.linspace(0, tmax, n + 1)
    vals = np.array([g(x + t * d) for t in ts])
    idx = np.nonzero(np.sign(vals[:-1]) != np.sign(vals[1:]))[0]
    slopes = [abs(vals[i + 1] - vals[i]) / (ts[1] - ts[0]) for i in idx]
    assert all(s > 0.05 for s in slopes)
    return [x + ts[i] * d for i in idx]


def unit(v):
    v = np.asarray(v, float)
    return v / np.linalg.norm(v)


X3 = np.array([0.3, 0.9, 0.05])
D3 = unit([0.2, -1.0, 0.02])
C3 = crossings(X3, D3)
assert g(X3) < 0 and len(C3) == 3
XO = np.array([-1.6, -1.2, 0.0])
DO = unit([1.0, 0.0, 0.0])
XI = np.array([0.3, 0.9, 0.0])
DI1 = unit([-0.4, 1.0, 0.0])
DI3 = unit([0.2, -1.0, 0.0])
CO, CI1, CI3 = crossings(XO, DO), crossings(XI, DI1), crossings(XI, DI3)
assert g(XO) > 0 and g(XI) < 0
assert (len(CO), len(CI1), len(CI3)) == (2, 1, 3)


def bean(s, phi):
    r = R(phi)
    return np.array([r * math.cos(phi) * math.cos(s), r * math.sin(phi), r * math.cos(phi) * math.sin(s)])


SURF = grid(bean, 0, 2 * math.pi, -math.pi / 2, math.pi / 2, 28, 22)
PROF = [(R(p) * math.cos(p), R(p) * math.sin(p)) for p in np.linspace(0, 2 * math.pi, 240)]
ALT = ("Two panels. On the left, a peanut-shaped closed surface lying on its side, with a point inside its right "
       "half and a ray from the point that leaves the right half, enters the left half and leaves it again, with the "
       "three crossings marked. On the right, the peanut-shaped outline in the plane, with a ray from an outside "
       "point that crosses it twice and two rays from an inside point that cross it once and three times.")


@figure("g4-stk-hypersurface", size=(FULL, 2.4), panels=2, ratios=(1, 1), view=(-35, 20), share=False, alt=ALT)
def hypersurface(a, b):
    s = Scene(a)
    s.surface(SURF, color="muted", edge="muted", width=0.05, k=(0.6, 0.9), opacity=0.45)
    end = X3 + 3.3 * D3
    s.curve([X3 + t * D3 for t in np.linspace(0, 3.3, 60)], color="series1", width=0.9, bias=2.0)
    s.arrow(end - 0.2 * D3, end, bias=2.0, color="series1", width=0.9)
    for p in C3:
        s.dot(p, r=0.04, color="series2", bias=2.1)
    s.dot(X3, r=0.045, color="ink", bias=2.1)
    s.draw()
    a.label(X3, "x", pos="right", gap=2.5, size="footnotesize")
    b.view(-1.8, 1.8, -1.8, 2.15)
    b.region(PROF, color="muted")
    b.path(PROF, color="ink", width=0.8, closed=True)
    for x, d, cs, t in ((XO, DO, CO, 3.3), (XI, DI1, CI1, 1.2), (XI, DI3, CI3, 2.5)):
        b.arrow(tuple(x[:2]), tuple((x + t * d)[:2]), color="series1", width=0.8)
        for p in cs:
            b.point(tuple(p[:2]), r=1.4, color="series2")
    b.point(tuple(XO[:2]), r=1.5)
    b.point(tuple(XI[:2]), r=1.5)
