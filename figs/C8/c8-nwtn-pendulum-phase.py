"""C8, Chapter 1, fig:nwtn-pendulum-phase. The phase portrait of the pendulum q'' = -sin q.

The orbits are level curves of the energy H(q, p) = p^2/2 - cos q. A swing with the amplitude A has H = -cos A and the
exact form q = 2 arcsin(k sin s), p = 2k cos s with k = sin(A/2). The separatrix H = 1 is p = +-2 cos(q/2), and a
rotation with H > 1 is p = +-sqrt(2(H + cos q)). For each drawn orbit the program runs the classical Runge-Kutta
method from one of its points for the time 12 and asserts that H stays constant to 1e-8.
"""

import math

import numpy as np
from nwtnkit import rk4

from mhb.figlib import figure, style

AMPS = (0.8, 1.6, 2.4)
ROTS = (1.5, 2.4)
Q0, Q1 = -1.25 * math.pi, 1.25 * math.pi


def field(z):
    return np.array([z[1], -math.sin(z[0])])


def H(z):
    return z[1] ** 2 / 2 - math.cos(z[0])


starts = [np.array([0.0, 2 * math.sin(a / 2)]) for a in AMPS]
starts += [np.array([0.0, math.sqrt(2 * (h + 1))]) for h in ROTS]
starts += [np.array([0.0, 2.0])]
for z0 in starts:
    path = rk4(field, z0, 12.0, 6000)
    assert max(abs(H(z) - H(z0)) for z in path) < 1e-8
for a in AMPS:
    k = math.sin(a / 2)
    for s in np.linspace(0, 2 * math.pi, 41):
        assert abs(H((2 * math.asin(k * math.sin(s)), 2 * k * math.cos(s))) + math.cos(a)) < 1e-12

QS = np.linspace(Q0, Q1, 401)

ALT = ("A strip of the plane with q across and p up. Around the origin sit three nested closed loops, the swings. "
       "Two accent curves shaped like an eye pass through open circles at minus pi and pi on the q axis: the "
       "separatrix. Above and below them wavy curves run across the strip, the rotations. Small arrows show that the "
       "motion goes clockwise.")


@figure("c8-nwtn-pendulum-phase", size=(5.3, 2.4), alt=ALT)
def portrait(c):
    c.axes(Q0, Q1, -3.1, 3.1, xlabel="q", ylabel="p", xticks=(-math.pi, math.pi), xticklabels=("", ""),
           yticks=(), halo=True, zero="")
    for q, text in ((-math.pi, r"-\pi"), (math.pi, r"\pi")):
        c.label((q, -0.42), text, pos="center", size="footnotesize")
    for a in AMPS:
        k = math.sin(a / 2)
        s = np.linspace(0, 2 * math.pi, 241)
        c.path([(2 * math.asin(k * math.sin(t)), 2 * k * math.cos(t)) for t in s], color="ink", width=style.VECTOR)
        c.arrow((-0.12, 2 * k), (0.12, 2 * k), color="ink", width=style.VECTOR)
    for h in ROTS:
        for sg in (1, -1):
            c.path([(q, sg * math.sqrt(2 * (h + math.cos(q)))) for q in QS], color="ink", width=style.VECTOR)
            y = sg * math.sqrt(2 * (h + 1))
            c.arrow((-0.12 * sg, y), (0.12 * sg, y), color="ink", width=style.VECTOR)
    for sg in (1, -1):
        c.curve([(q, sg * 2 * abs(math.cos(q / 2))) for q in QS])
    c.point((0, 0), color="ink", r=1.8)
    for q in (-math.pi, math.pi):
        c.point((q, 0), hollow=True, r=2.0)
