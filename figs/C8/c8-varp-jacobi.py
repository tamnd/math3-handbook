"""C8, Chapter 3, fig:varp-jacobi. Motions of the energy 1 in the well U = (x^2 + 2 y^2)/2.

The motions start at the origin with the speed sqrt(2) in the directions 0, 35, 70 and 90 degrees. In the exact
solution x = v1 sin t and y = v2 sin(sqrt(2) t)/sqrt(2). The program integrates x'' = -x, y'' = -2y with the
Runge-Kutta method and asserts the exact solution, the energy 1 and U <= 1 all the way. The motions along the axes
reach the ellipse U = 1 at (sqrt(2), 0) and (0, 1), at rest. The other two stay inside.
"""

import math

import numpy as np
from varpkit import rk4

from mhb.figlib import figure, style

R2 = math.sqrt(2)
ENDT = {0: math.pi / 2, 35: 5.2, 70: 3.6, 90: math.pi / 2 / R2}


def field(z):
    return np.array([z[2], z[3], -z[0], -2 * z[1]])


def well(z):
    return (z[:, 0] ** 2 + 2 * z[:, 1] ** 2) / 2


RUNS = {}
for deg, t1 in ENDT.items():
    a = math.radians(deg)
    v = (R2 * math.cos(a), R2 * math.sin(a))
    Z = rk4(field, (0, 0, *v), t1, 2000)
    t = np.linspace(0, t1, 2001)
    assert np.max(np.abs(Z[:, 0] - v[0] * np.sin(t))) < 1e-9
    assert np.max(np.abs(Z[:, 1] - v[1] * np.sin(R2 * t) / R2)) < 1e-9
    assert np.max(np.abs(well(Z) + (Z[:, 2] ** 2 + Z[:, 3] ** 2) / 2 - 1)) < 1e-9
    assert np.max(well(Z)) <= 1 + 1e-9
    RUNS[deg] = Z
assert math.dist(RUNS[0][-1, :2], (R2, 0)) < 1e-9 and math.dist(RUNS[90][-1, :2], (0, 1)) < 1e-9
assert max(well(RUNS[35])) < 1 and max(well(RUNS[70])) < 1

ALT = ("A shaded ellipse, wider than high. From its center four curves start in different directions. The one to the "
       "right and the one straight up end on the ellipse. The other two bend, turn around inside the ellipse and "
       "never reach its edge.")


@figure("c8-varp-jacobi", size=(4.4, 3.2), alt=ALT)
def jacobi(c):
    ell = [(R2 * math.cos(2 * math.pi * k / 240), math.sin(2 * math.pi * k / 240)) for k in range(240)]
    c.region(ell, color="light", k=0.6, edge="ink", width=style.CTRL)
    for (deg, Z), col in zip(RUNS.items(), ("series1", "series2", "series3", "series4")):
        pts = [(float(z[0]), float(z[1])) for z in Z[::10]]
        c.path(pts, color=col, width=style.CURVE, arrow="->" if deg in (35, 70) else "")
    c.point((R2, 0), color="series1", r=2.2)
    c.point((0, 1), color="series4", r=2.2)
    c.point((0, 0), color="ink", r=2.2)
    c.label((-1.0, 1 / R2), "U = 1", pos="above left", size="footnotesize")
    c.label((-0.62, 0.42), "U < 1", pos="center", size="footnotesize")
