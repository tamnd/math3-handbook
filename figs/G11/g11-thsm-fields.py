"""G11, Chapter 3, fig:thsm-fields. Two tangent fields on the sphere S^2.

(a) The height field v(x) = e3 - x3 x of @eq:thsm-height, seen from the side: the sphere is projected to the plane of x1 and
x3, and v is drawn at points of five meridians. The projected vector is (-x3 x1, 1 - x3^2). The program checks that v is
tangent, that it is 0 only at the poles, and that its component along e3 is positive away from the poles, so the flow goes up
from S to N.
(b) The field w = -z^2 in the chart z at N. The flow lines of the constant field e1 in the plane of p are the horizontal lines,
and z = 1/conj(p) carries them to the circles through 0 with the centres i c and the radii |c|, and to the real axis. The
program checks that -z^2 is tangent to these circles and that it winds twice round 0 on a small circle.
"""

import cmath
import math

import numpy as np

from mhb.figlib import FULL, figure

PHIS = [math.radians(180 + 30 * k) for k in range(1, 6)]       # five meridians on the front half (x2 < 0)
THETAS = [math.radians(t) for t in (40, 75, 105, 140)]
SCALE = 0.32


def sphere_point(th, ph):
    return np.array([math.sin(th) * math.cos(ph), math.sin(th) * math.sin(ph), math.cos(th)])


def height(x):
    return np.array([0.0, 0.0, 1.0]) - x[2] * x


for ph in PHIS:
    for th in THETAS:
        x = sphere_point(th, ph)
        v = height(x)
        assert abs(v @ x) < 1e-12 and v[2] > 0 and np.linalg.norm(v) > 0.1
        assert x[1] < 0                                             # a point of the front half
for x in (np.array([0, 0, 1.0]), np.array([0, 0, -1.0])):
    assert np.allclose(height(x), 0)

RHOS = [0.22, 0.45, 0.8]                                       # the radii of the circles in panel (b)
for c in RHOS + [-r for r in RHOS]:
    for t in np.linspace(0.1, 6.2, 25):
        z = 1j * c + abs(c) * cmath.exp(1j * t)
        f = -z * z
        assert abs(((z - 1j * c).conjugate() * f).real) < 1e-9    # -z^2 is tangent to the circle
turn = 0.0
prev = -(0.1 + 0j) ** 2
for k in range(1, 401):
    z = 0.1 * cmath.exp(2j * math.pi * k / 400)
    cur = -z * z
    turn += cmath.phase(cur / prev)
    prev = cur
assert round(turn / (2 * math.pi)) == 2

ALT = ("Two panels. On the left, a circle, the outline of the sphere, with the points N at the top and S at the bottom. Five "
       "meridians run from S to N, and short arrows on them all point upwards along the meridians, away from S and towards N. "
       "On the right, a small part of the plane of the chart z near N, which is the point 0. Three pairs of circles touch the "
       "horizontal axis at 0, one circle of each pair above the axis and one below. Arrows on the circles and on the axis "
       "show the field minus z squared, which is tangent to them. It vanishes only at 0.")


@figure("g11-thsm-fields", size=(FULL, 2.5), panels=2, alt=ALT)
def fields(a, b):
    a.circle((0, 0), 1.0, color="ink", width=0.9)
    for ph in PHIS:
        pts = [(math.sin(t) * math.cos(ph), math.cos(t)) for t in np.linspace(0, math.pi, 61)]
        a.path(pts, color="muted", width=0.5)
        for th in THETAS:
            x = sphere_point(th, ph)
            v = height(x)
            p = np.array([x[0], x[2]])
            a.arrow(p, p + SCALE * np.array([v[0], v[2]]), color="accent", width=0.8)
    a.point((0, 1), "N", pos="above", gap=3)
    a.point((0, -1), "S", pos="below", gap=3)
    b.view(-1.75, 1.75, -1.75, 1.75)
    b.segment((-1.7, 0), (1.7, 0), color="muted", width=0.5)
    for c in RHOS + [-r for r in RHOS]:
        b.circle((0, c), abs(c), color="muted", width=0.5)
        for t in (0.5 * math.pi, 0.15 * math.pi, 0.85 * math.pi):
            z = 1j * c + abs(c) * cmath.exp(1j * t * (1 if c > 0 else -1))
            f = -z * z
            u = 0.22 * f / abs(f)
            b.arrow((z.real, z.imag), (z.real + u.real, z.imag + u.imag), color="accent", width=0.8)
    for x in (-1.3, -0.7, 0.7, 1.3):
        b.arrow((x, 0), (x - 0.22, 0), color="accent", width=0.8)
    b.point((0, 0))
    b.label((0.1, -0.02), "N", pos="right", gap=1, halo=True)
    b.label((1.7, 0), "z", pos="below left", color="muted", gap=3)
