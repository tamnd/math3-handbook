"""G8, Chapter 9, fig:rtop-toponogov.

(a) The ellipsoid with the half axes 1, 1.2, 1.5 and the triangle p, x, y of Section 9.9: two sides of length 1 from p with the angle of 60 degrees,
and the shortest geodesic from x to y, by shooting. (b) The triangle with the same sides on the sphere of radius 1.8, which has the least curvature
0.30864 of the ellipsoid. The program checks the third side 0.92143 and all angles.
"""

import math

import numpy as np

from g8lcckit import Scene, ellipsoid, grid, sphere
from g8rtopkit import frame, path, shoot, side, unit
from g8svarkit import draw_curve
from mhb.figlib import FULL, figure

AXES = (1.0, 1.2, 1.5)
KMIN = 1 / 1.8 ** 2
P = ellipsoid(1.1, 0.5, AXES)
u, ju = frame(AXES, P, (0, 0, 1))
v = 0.5 * u + math.sqrt(0.75) * ju
SIDES = [path(AXES, P, u, 1)[0], path(AXES, P, v, 1)[0]]
X, Y = SIDES[0][-1], SIDES[1][-1]
D, w = shoot(AXES, X, Y)
SIDES.append(path(AXES, X, w, D)[0])
at = lambda p, q, r: math.degrees(math.acos(shoot(AXES, p, q)[1] @ shoot(AXES, p, r)[1]))
assert abs(KMIN - 0.30864) < 5e-6 and abs(D - 0.921433) < 2e-6
assert np.allclose([at(P, X, Y), at(X, P, Y), at(Y, P, X)], [60, 69.6042, 68.1488], atol=1e-3)
R = 1.8
apex = 2 * math.asin(math.sin(D / 2 / R) / math.sin(1 / R))
base = math.acos((math.cos(1 / R) - math.cos(1 / R) * math.cos(D / R)) / (math.sin(1 / R) * math.sin(D / R)))
assert np.allclose(np.degrees([apex, base]), [57.3729, 65.0670], atol=1e-3)
assert abs(side(KMIN, 1, 1, apex) - D) < 1e-9


def arc(p, q, n=60):
    a = math.acos(p @ q)
    return [R * (math.sin(a * (1 - t)) * p + math.sin(a * t) * q) / math.sin(a) for t in np.linspace(0, 1, n + 1)]


# the model triangle has its centre at the point of the sphere with the same normal as the ellipsoid at the centre of (a)
C = unit(unit((P + X + Y) / 3) / 1)
e, je = frame((1, 1, 1), C, u)
turn = lambda c, s, d: math.cos(d) * C + math.sin(d) * (c * e + s * je)
# p, x, y as unit vectors: p below the centre, the axis of symmetry in the direction of the bisector of the angle at p
half = apex / 2
ax_dir = lambda p0, dirv, d: math.cos(d) * p0 + math.sin(d) * dirv
p0 = turn(-math.cos(math.pi / 6), -math.sin(math.pi / 6), 0.55 / R)
b0 = unit(C - (C @ p0) * p0)
jb = np.cross(p0, b0)
x0 = ax_dir(p0, math.cos(half) * b0 - math.sin(half) * jb, 1 / R)
y0 = ax_dir(p0, math.cos(half) * b0 + math.sin(half) * jb, 1 / R)
assert abs(R * math.acos(x0 @ y0) - D) < 1e-9
ALT = ("On the left an ellipsoid with a triangle of three curves and its angles 60, 69.60 and 68.15 degrees. On the right a larger sphere with a "
       "triangle with the same sides and the smaller angles 57.37, 65.07 and 65.07 degrees.")


@figure("g8-rtop-toponogov", size=(FULL, 2.5), panels=2, ratios=(1.0, 1.35), share=True, view=(28, 24), alt=ALT)
def picture(a, b):
    c = Scene(a)
    c.surface(grid(lambda s, t: ellipsoid(s, t, AXES), 0, math.pi, 0, 2 * math.pi, 20, 36), color="light", width=0.05, k=(0.35, 0.95))
    c.draw()
    eye = np.array(c.cam.eye)
    for s, col in zip(SIDES, ("ink", "ink", "accent")):
        draw_curve(a, s, eye, w=1 / np.array(AXES) ** 2, color=col, width=1.5)
    d = Scene(b)
    d.surface(grid(lambda s, t: sphere(s, t, R), 0, math.pi, 0, 2 * math.pi, 20, 36), color="light", width=0.05, k=(0.35, 0.95))
    d.draw()
    for s, col in ((arc(p0, x0), "ink"), (arc(p0, y0), "ink"), (arc(x0, y0), "accent")):
        draw_curve(b, s, eye, color=col, width=1.5)
    for ax, pts, names in ((a, (P, X, Y), ("60", "69.60", "68.15")), (b, (R * p0, R * x0, R * y0), ("57.37", "65.07", "65.07"))):
        for q, name, text, pos in zip(pts, "pxy", names, ("below", "above", "left")):
            ax.point(q, r=1.7)
            ax.label(q, f"{name}\\colon {text}^\\circ", pos=pos, size="footnotesize", gap=4, halo=True)
