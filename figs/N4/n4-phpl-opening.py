"""N4, Chapter 11, fig:phpl-opening. The portrait of the pendulum x' = y, y' = -sin x.

The orbits are level curves of E = y^2/2 - cos x. A swing with the amplitude a has
E = -cos a, and with k = sin(a/2) it is x = 2 arcsin(k sin phi), y = 2k cos phi, which is exact: then
cos x = 1 - 2 k^2 sin^2 phi and y^2/2 = 2 k^2 cos^2 phi, so E = 2k^2 - 1 = -cos a. A rotation with E > 1 is
y = +-sqrt(2(E + cos x)), and the separatrices E = 1 are y = +-2 cos(x/2). The program checks the parametrization
and that E stays constant to 1e-9 along a solution by rk4 from a point of each drawn level.
"""

import math

import numpy as np
from n4kit import frame
from phplkit import solve

from mhb.figlib import FULL, figure, style

BOX = (-3 * math.pi, 3 * math.pi, -3.0, 3.0)
AMPS = (0.9, 1.7, 2.4)
ROTS = (1.6, 3.0)


def pend(p):
    return np.array([p[1], -math.sin(p[0])])


def energy(p):
    return 0.5 * p[1] ** 2 - math.cos(p[0])


def swing(a, n=240):
    k = math.sin(a / 2)
    ph = np.linspace(0, 2 * math.pi, n + 1)
    return np.column_stack([2 * np.arcsin(k * np.sin(ph)), 2 * k * np.cos(ph)])


for a in AMPS:
    s = swing(a)
    assert np.max(np.abs([energy(p) + math.cos(a) for p in s])) < 1e-12
    path = solve(pend, s[0], 12.0, 6000)
    assert max(abs(energy(p) - energy(s[0])) for p in path) < 1e-9
for e in ROTS + (1.0,):
    p0 = np.array([0.0, math.sqrt(2 * (e + 1))])
    if e > 1:
        path = solve(pend, p0, 6.0, 3000)
        assert max(abs(energy(p) - e) for p in path) < 1e-9

XS = np.linspace(BOX[0], BOX[1], 721)

ALT = ("A wide strip of curves. Three nested closed loops sit around each of the points at 0 and plus or minus two "
       "pi on the horizontal axis. Above and below them wavy curves run across the whole strip. Accent curves shaped "
       "like eyes join the open circles at the odd multiples of pi and separate the loops from the wavy curves.")


@figure("n4-phpl-opening", size=(FULL, 2.1), alt=ALT)
def opening(c):
    frame(c, *BOX)
    for kk in (-1, 0, 1):
        sh = 2 * kk * math.pi
        for a in AMPS:
            s = swing(a)
            c.path([(float(x + sh), float(y)) for x, y in s], color="ink", width=style.CTRL)
            top = (float(sh), float(2 * math.sin(a / 2)))
            c.arrow((top[0] - 0.05, top[1]), (top[0] + 0.25, top[1]), color="ink", width=style.CTRL)
    for e in ROTS:
        ys = np.sqrt(2 * (e + np.cos(XS)))
        for sg in (1, -1):
            c.path([(float(x), float(sg * y)) for x, y in zip(XS, ys)], color="ink", width=style.CTRL)
            for x in (-2 * math.pi + 0.5, 0.5, 2 * math.pi + 0.5):
                y = sg * math.sqrt(2 * (e + math.cos(x)))
                c.arrow((x - 0.15 * sg, y), (x + 0.15 * sg, y), color="ink", width=style.CTRL)
    ys = 2 * np.abs(np.cos(XS / 2))
    for sg in (1, -1):
        c.path([(float(x), float(sg * y)) for x, y in zip(XS, ys)], color="accent", width=style.CURVE)
    for kk in (-1, 0, 1):
        c.point((2 * kk * math.pi, 0), color="ink", r=2.0)
    for kk in (-3, -1, 1, 3):
        c.point((kk * math.pi, 0), hollow=True, r=2.0)
    c.label((math.pi, 0), r"\pi", pos="below right", size="footnotesize", halo=True, gap=3)
    c.label((-math.pi, 0), r"-\pi", pos="below left", size="footnotesize", halo=True, gap=3)
