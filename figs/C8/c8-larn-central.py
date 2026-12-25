"""C8, Chapter 10, fig:larn-central. The rosette orbit in the plane and on its torus.

m = 1, U = -1/r - 0.05/r^2, M = 1.2, E = -0.33. The program integrates r' = p, p' = -dU_eff/dr, theta' = M/r^2 with
the Runge-Kutta method from r = 1. It asserts that E stays constant, that r returns after T_r = 11.718283 with the growth
2 pi sqrt(72/67) of theta, and that r stays between 1 and 67/33. In (b) the torus has the profile (r, 1.6 p_r).
"""

import math

import numpy as np
from larnkit import Torus, rk4

from mhb.figlib import figure, style

M, E, LO, HI, TR = 1.2, -0.33, 1.0, 67 / 33, 11.718283


def field(z):
    r = z[0]
    return np.array([z[1], (M * M - 0.1) / r**3 - 1 / r**2, M / r**2])


def energy(z):
    return z[1] ** 2 / 2 + (M * M - 0.1) / (2 * z[0] ** 2) - 1 / z[0]


N = 400
RUN = rk4(field, (1.0, 0.0, 0.0), TR / N, 27 * N)
assert max(abs(energy(z) - E) for z in RUN) < 1e-8
assert np.abs(RUN[N] - np.array([1, 0, 2 * math.pi * math.sqrt(72 / 67)])).max() < 1e-5
assert all(LO - 1e-6 < z[0] < HI + 1e-6 for z in RUN)
S = 1.6
prof = [((LO + HI) / 2 + (HI - LO) / 2 * math.cos(t), math.sin(t)) for t in np.linspace(0, 2 * math.pi, 240, endpoint=False)]
prof = [(r, S * math.copysign(math.sqrt(max(0.0, 2 * (E + 1 / r) - (M * M - 0.1) / r**2)), s)) for r, s in prof]
T = Torus(prof, el=42)

ALT = ("Left: a curve in the plane that runs around the center many times between two dashed circles and turns a "
       "little in each round, so that it fills the ring. Right: a torus seen obliquely with one long smooth curve that "
       "winds around it several times; the hidden parts are dashed.")


@figure("c8-larn-central", size=(5.2, 2.5), panels=2, share=False, ratios=(1.0, 1.2), alt=ALT)
def central(a, b):
    a.view(-2.3, 2.3, -2.2, 2.2)
    for r in (LO, HI):
        a.circle((0, 0), r, color="muted", width=style.VECTOR, dash="dashed")
    a.path([(z[0] * math.cos(z[2]), z[0] * math.sin(z[2])) for z in RUN[::5]], color="accent", width=style.VECTOR)
    a.point((0, 0), color="ink", r=1.9)
    b.view(-2.3, 2.3, -1.85, 1.85)
    T.mesh(b)
    T.outline(b)
    t0 = math.radians(-150)
    pts = [np.array([z[0] * math.cos(z[2] + t0), z[0] * math.sin(z[2] + t0), S * z[1]]) for z in RUN[:7 * N + 1:2]]
    T.draw(b, pts, color="accent")
