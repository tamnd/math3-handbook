"""C8, Chapter 6, fig:rigb-top-nutation. Three paths of the axis of a Lagrange top on the unit sphere.

I1 = 1, I3 = 1/2, m g l = 1, M3 = 3, and each top starts at theta = 60 degrees with theta' = 0. The rate phi'(0) is 0.2
in (a), 0 in (b), which is the released top of ex:rigb-top-release, and -0.4 in (c). Then M_z = phi'(0) sin^2(60) +
3/2. Runge-Kutta for (phi, theta, theta') with eq:rigb-top-rates. The program asserts that E_* is constant to 1e-9, that
theta stays between its start and the second zero of the cubic, that phi' > 0 in (a), phi' >= 0 with zeros at theta_1 in
(b), and that phi' changes its sign in (c). For (b) theta_2 = 72.6962 degrees.
"""

import math

import numpy as np
from rigbkit import DEG, Scene, grid, rk4, sphere, visible_runs

from mhb.figlib import figure, style

M3 = 3.0
T0 = 60 * DEG
H, N = 0.005, 4000


def run(rate):
    mz = rate * math.sin(T0) ** 2 + M3 * math.cos(T0)

    def f(z):
        s, c = math.sin(z[1]), math.cos(z[1])
        q = (mz - M3 * c) / s ** 2
        return np.array([q, z[2], q * q * s * c - M3 * q * s + s])

    z = rk4(f, (0.0, T0, 0.0), H, N)
    s, c = np.sin(z[:, 1]), np.cos(z[:, 1])
    e = z[:, 2] ** 2 / 2 + (mz - M3 * c) ** 2 / (2 * s * s) + c
    assert np.abs(e - e[0]).max() < 1e-9
    # the cubic 2(1 - u^2)(e - u) - (mz - 3u)^2 has the zeros cos(theta_1), cos(theta_2) and one above 1
    roots = sorted(np.roots([2, -2 * e[0] - 9, -2 + 6 * mz, 2 * e[0] - mz ** 2]).real)
    lo, hi = math.acos(roots[1]), math.acos(roots[0])
    assert roots[2] > 1 and abs(lo - T0) < 1e-7
    assert abs(z[:, 1].min() - lo) < 1e-5 and abs(z[:, 1].max() - hi) < 1e-4
    return z, (mz - M3 * c) / s ** 2, lo, hi


RUNS = [run(r) for r in (0.2, 0.0, -0.4)]
assert RUNS[0][1].min() > 0.1
assert RUNS[1][1].min() > -1e-9 and abs(RUNS[1][3] / DEG - 72.6962) < 1e-4
assert RUNS[2][1].min() < -0.3 and RUNS[2][1].max() > 0.3

ALT = ("Three shaded spheres, each with two thin horizontal circles. In (a) the path between the circles is a smooth wave. "
       "In (b) it has sharp cusps on the upper circle. In (c) it makes small loops at the upper circle.")

# the paths start on the back of the sphere, so that their two ends are hidden
BACK = 210 * DEG


def axis(phi, theta):
    return np.array([math.sin(theta) * math.sin(phi), -math.sin(theta) * math.cos(phi), math.cos(theta)])


@figure("c8-rigb-top-nutation", size=(5.3, 2.2), panels=3, view=(-60, 38), alt=ALT)
def nutation(*cs):
    for c, (z, _, lo, hi) in zip(cs, RUNS):
        s = Scene(c)
        s.surface(grid(sphere, 0, 2 * math.pi, -math.pi / 2, math.pi / 2, 40, 20), color="ink", edge=None, width=0,
                  k=(0.82, 0.98))
        s.draw()
        eye = c.camera.eye
        ts = np.linspace(0, 2 * math.pi, 181)
        c.path([math.cos(t) * c.camera.right + math.sin(t) * c.camera.up for t in ts[:-1]], color="muted",
               width=style.CONSTR, closed=True)
        for th in (lo, hi):
            for piece, seen in visible_runs([axis(t, th) for t in np.linspace(0, 2 * math.pi, 361)],
                                            lambda p: p @ eye > 0):
                if seen and len(piece) > 1:
                    c.path(piece, color="muted", width=style.CTRL)
        last = int(np.argmax(z[:, 0] > 2 * math.pi)) or N
        for piece, seen in visible_runs([axis(q[0] + BACK, q[1]) for q in z[:last + 1:4]], lambda p: p @ eye > 0):
            if seen and len(piece) > 1:
                c.path(piece, color="accent", width=style.CURVE)
