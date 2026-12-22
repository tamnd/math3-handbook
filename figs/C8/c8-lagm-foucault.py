"""C8, Chapter 2, fig:lagm-foucault. The path of Foucault's pendulum from above.

The equation is z'' + 2 i w z' + nu^2 z = 0 with nu = 1 and w = Omega sin(beta) = 0.05, z = y1 + i y2, and the bob
starts at rest at z = 1. The curve is the closed form z = e^{-iwt}(c1 e^{i mu t} + c2 e^{-i mu t}) with
mu = sqrt(nu^2 + w^2), drawn up to the first cusp after a turn by a half circle. The program asserts the start, the
agreement with a Runge-Kutta run to 1e-8, and that the bob is at rest on the unit circle at the times k pi/mu.
"""

import cmath
import math

import numpy as np
from lagmkit import rk4

from mhb.figlib import figure, style

NU, W = 1.0, 0.05
MU = math.sqrt(NU ** 2 + W ** 2)
C1, C2 = (1 + W / MU) / 2, (1 - W / MU) / 2


def z(t):
    return cmath.exp(-1j * W * t) * (C1 * cmath.exp(1j * MU * t) + C2 * cmath.exp(-1j * MU * t))


def dz(t, h=1e-5):
    return (z(t + h) - z(t - h)) / (2 * h)


assert abs(z(0) - 1) < 1e-12 and abs(dz(0)) < 1e-9
K = 21
for k in range(K + 1):
    t = k * math.pi / MU
    assert abs(abs(z(t)) - 1) < 1e-12 and abs(dz(t)) < 1e-9
RUN = rk4(lambda y: np.array([y[2], y[3], -NU ** 2 * y[0] + 2 * W * y[3], -NU ** 2 * y[1] - 2 * W * y[2]]),
          [1, 0, 0, 0], 0.005, 4000)
assert max(abs(complex(RUN[i, 0], RUN[i, 1]) - z(0.005 * i)) for i in range(0, 4001, 50)) < 1e-8

ALT = ("A circle drawn with a thin dashed line and a path inside it. The path starts at a dot at the right end, runs "
       "nearly through the center to the other side, touches the circle in a cusp, and comes back a little turned, "
       "again and again, so that it forms a star with many points.")


@figure("c8-lagm-foucault", size=(3.0, 3.0), alt=ALT)
def foucault(c):
    c.path([(math.cos(t), math.sin(t)) for t in np.linspace(0, 2 * math.pi, 181)[:-1]], color="muted",
           width=style.CONSTR, dash="dashed", closed=True)
    pts = [z(t) for t in np.linspace(0, K * math.pi / MU, K * 60 + 1)]
    c.path([(p.real, p.imag) for p in pts], color="accent", width=0.8)
    c.point((1, 0), color="ink", r=2.0)
    c.label((1.02, 0), "y_1", pos="right", gap=4)
    c.label((0, 1.02), "y_2", pos="above", gap=3)
