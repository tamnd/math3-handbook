"""C8, Chapter 2, fig:lagm-magnetic. A charge in a constant magnetic field, without and with an electric field.

With c = eB/m = 1 the equations are x'' = y', y'' = u - x' (ex:lagm-magnetic with u = 0, ex:lagm-drift with
u = E0/B = 0.3). The curves are the closed forms, and the program asserts them against Runge-Kutta runs to 1e-8. It
asserts that the three circles of (a) have the radii 0.5, 1, 1.5 and close after 2 pi, and that both curves of (b)
move by 2 pi u in each period.
"""

import math

import numpy as np
from lagmkit import rk4

from mhb.figlib import figure, style

U = 0.3


def path(vx, u, t):
    """The position at the time t from the origin with the velocity (vx, 0)."""
    a = vx - u
    return np.array([u * t + a * math.sin(t), -a * (1 - math.cos(t))])


def field(u):
    return lambda z: np.array([z[2], z[3], z[3], u - z[2]])


for vx, u in ((0.5, 0.0), (1.0, 0.0), (1.5, 0.0), (0.0, U), (0.9, U)):
    run = rk4(field(u), [0, 0, vx, 0], 0.005, 2000)
    assert max(np.max(np.abs(run[i, :2] - path(vx, u, 0.005 * i))) for i in range(0, 2001, 20)) < 1e-8
    assert np.allclose(path(vx, u, 2 * math.pi), (2 * math.pi * u, 0), atol=1e-12)
for vx in (0.5, 1.0, 1.5):
    assert all(abs(np.linalg.norm(path(vx, 0, t) - (0, -vx)) - vx) < 1e-12 for t in np.linspace(0, 6, 40))

ALT = ("Two panels. The first shows three circles of different sizes that touch at their common top point, a dot, with "
       "arrows that run clockwise. The second shows two curves that move to the right: a lower cycloid with cusps, and "
       "an upper curve with a small loop in each period.")


@figure("c8-lagm-magnetic", size=(5.2, 2.3), panels=2, share=False, ratios=(1.0, 1.75), alt=ALT)
def magnetic(a, b):
    a.view(-1.7, 1.7, -3.2, 0.4)
    ts = np.linspace(0, 2 * math.pi, 181)
    for vx in (0.5, 1.0, 1.5):
        a.curve([tuple(path(vx, 0, t)) for t in ts])
        p, q = path(vx, 0, 1.5), path(vx, 0, 1.62)
        a.arrow(tuple(p), tuple(q), color="accent", width=style.VECTOR)
    a.point((0, 0), color="ink", r=2.0)

    T = 6 * math.pi
    b.view(-0.5, T * U + 0.7, -0.75, 2.75)
    ts = np.linspace(0, T, 541)
    b.curve([tuple(path(0, U, t)) for t in ts])
    up = 1.95
    b.curve([tuple(path(0.9, U, t) + (0, up)) for t in ts])
    b.point((0, 0), color="ink", r=2.0)
    b.point((0, up), color="ink", r=2.0)
    b.arrow((1.6, -0.4), (1.6 + 1.5, -0.4), color="ink", width=style.VECTOR, label=r"E_0/B", pos="below")
    b.arrow((-0.35, 0.9), (-0.35, 1.5), color="ink", width=style.VECTOR, label=r"\mathbf{E}", pos="right")
