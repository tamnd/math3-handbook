"""C8, Chapter 6, fig:rigb-poinsot. The inertia ellipsoid of I = (1, 2, 3) rolls on the fixed plane.

The start is Omega = (1, 1, 1), so 2E = 6, |M|^2 = 14, and the plane has the distance delta = sqrt(3/7) from the center.
R(0) takes M(0) to the vertical, so the plane is z = delta; the picture shows it above the ellipsoid, like a glass
plate. The contact point is x = R Omega/sqrt(2E). The program asserts that x stays in the plane and on the ellipsoid,
that the ellipsoid does not cross the plane, that the velocity Omega_s x x is 0, and that the herpolhode lies between
the radii sqrt(1/63) and sqrt(8/63) and reaches both.
"""

import math

import numpy as np
from rigbkit import Scene, free, grid, sphere, to_vertical, visible_runs

from mhb.figlib import figure, style

I = np.array([1.0, 2.0, 3.0])
W0 = np.array([1.0, 1.0, 1.0])
H, N = 0.004, 5200
WS, RS = free(I, W0, to_vertical(I * W0), H, N)
ROOT = math.sqrt(6)
DELTA = math.sqrt(3 / 7)
X = np.array([R @ w for R, w in zip(RS, WS)]) / ROOT
RAD = np.hypot(X[:, 0], X[:, 1])
assert np.abs(X[:, 2] - DELTA).max() < 1e-5
assert max(abs((I * w) @ w / 6 - 1) for w in WS) < 1e-9
assert all(np.linalg.norm(np.cross(R @ w, x)) < 1e-12 for R, w, x in zip(RS, WS, X))
assert abs(RAD.min() - math.sqrt(1 / 63)) < 1e-4 and abs(RAD.max() - math.sqrt(8 / 63)) < 1e-4
AX = 1 / np.sqrt(I)
KA = 500
RA = RS[KA]

ALT = ("An ellipsoid with a shaded surface under a translucent horizontal plate that touches it at a dot. A thick closed "
       "curve on the ellipsoid passes through the dot. On the plate a second curve winds around the foot of the vertical "
       "arrow M_s.")


def ell(u, v):
    return RA @ (AX * sphere(u, v))


P = grid(ell, 0, 2 * math.pi, -math.pi / 2, math.pi / 2, 64, 32)
assert P[..., 2].max() < DELTA + 1e-12


@figure("c8-rigb-poinsot", size=(4.6, 3.0), view=(-60, 33), alt=ALT)
def poinsot(c):
    eye = c.camera.eye
    s = Scene(c)
    s.surface(P, color="ink", edge="muted", width=0.08, k=(0.72, 0.96))
    s.draw()
    pol = [RA @ (w / ROOT) for w in WS[:1 + round(12.0 / H)]]
    n = lambda p: (RA @ (I * (RA.T @ p))) @ eye > 0
    # one turn of the polhode: up to the first return of Omega to the start
    d = np.linalg.norm(WS[200:] - WS[0], axis=1)
    turn = 200 + int(np.argmax((d[1:-1] < d[:-2]) & (d[1:-1] < d[2:]) & (d[1:-1] < 0.01))) + 1
    assert d[turn - 200] < 0.01
    for piece, seen in visible_runs(pol[:turn + 1], n):
        if seen:
            c.path(piece[::4] + [piece[-1]], color="accent", width=1.5)
        else:
            c.path(piece[::4] + [piece[-1]], color="accent", width=style.CTRL, dash="dashed")
    a = 1.02
    c.path([(-a, -a, DELTA), (a, -a, DELTA), (a, a, DELTA), (-a, a, DELTA)], closed=True, color="muted",
           width=style.CONSTR, fill="accent!12", opacity=0.45)
    c.path(X[:2 * turn + 1:8], color="ink", width=0.8)
    foot = np.array([0, 0, DELTA])
    c.arrow(foot, foot + [0, 0, 0.75], color="ink", width=1.2)
    c.label(foot + [0, 0, 0.75], r"\mathbf{M}_s", pos="above", gap=4)
    c.point(X[KA], color="accent", r=2.6)
    c.label((a, -a, DELTA), r"\Pi", pos="below", gap=3)
