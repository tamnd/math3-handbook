"""G9, Chapter 11, fig:hpri-torus. A torus of revolution after one and after two corrugations.

The loops are those of eq:hpri-bessel-loop with l = 1. Their integrals are written as series of Bessel functions. The
program checks the derivatives of the two maps: with 20 and 2000 waves the lengths are near 1 and the angle is nearly
right. The second picture has only 120 waves in the second step, so that they can be seen.
"""

import numpy as np

from _hpri import TAU, paint, show
from mhb.figlib import FULL, figure
from mhb.figlib.space import Camera

R, RHO, N1 = 0.1, 0.045, 20
GRID = np.linspace(0, 2.404, 2001)
Q = TAU * (np.arange(256) + 0.5) / 256
TABLE = [np.cos(k * Q - np.multiply.outer(GRID, np.sin(Q))).mean(axis=1) for k in range(19)]


def bessel(k, a):
    return np.interp(a, GRID, TABLE[k])


def swing(c):
    """The number alpha with J(alpha) = c."""
    return np.interp(-c, -TABLE[0], GRID)


def wave(a, u):
    """The two components of the integral from 0 to u of the loop minus its mean."""
    along, across = 0 * (a + u), 0 * (a + u)
    for k in range(9):
        if k:
            along = along + 2 * (-1) ** k * bessel(2 * k, a) * np.sin(2 * k * TAU * u) / (2 * k * TAU)
        across = across + 2 * (-1) ** k * bessel(2 * k + 1, a) * np.sin((2 * k + 1) * TAU * u) / ((2 * k + 1) * TAU)
    return along, across


def meridian(y):
    """Radius and height after the first step."""
    along, across = wave(np.full_like(y, swing(TAU * RHO)), N1 * y)
    c, s = np.cos(TAU * y), np.sin(TAU * y)
    return np.array([R + RHO * c + (across * c - along * s) / N1, RHO * s + (across * s + along * c) / N1])


def first(x, y):
    r, z = meridian(y)
    return np.array([r * np.cos(TAU * x), r * np.sin(TAU * x), z + 0 * x])


def second(x, y, n2):
    e = 1e-6
    r, z = meridian(y)
    d = meridian(y + e) - meridian(y - e)
    d /= np.hypot(*d)
    along, across = wave(swing(TAU * r), n2 * x)
    r, z, t = r + across * d[1] / n2, z - across * d[0] / n2, along / n2
    c, s = np.cos(TAU * x), np.sin(TAU * x)
    return np.array([r * c - t * s, r * s + t * c, z + 0 * t])


Y = np.arange(4000) / 4000
assert 0.971 < TAU * meridian(Y)[0].max() < 0.973
SIZES = []
for u in np.arange(12) / 12:
    x, e = np.full_like(Y, (3 + u) / 2000), 1e-6
    a = (second(x + e / 20, Y, 2000) - second(x - e / 20, Y, 2000)) / (e / 10)
    b = (second(x, Y + e, 2000) - second(x, Y - e, 2000)) / (2 * e)
    p, q = np.linalg.norm(a, axis=0), np.linalg.norm(b, axis=0)
    SIZES.append([p.min(), p.max(), q.min(), q.max(), np.abs((a * b).sum(axis=0) / p / q).max()])
SIZES = np.array(SIZES)
assert SIZES[:, 0].min() > 0.999 and SIZES[:, 1].max() < 1.001
assert SIZES[:, 2].min() > 0.91 and SIZES[:, 3].max() < 1.09 and SIZES[:, 4].max() < 0.0003

ALT = ("Two shaded surfaces. On the left, a torus with twenty round grooves that run around the axis. On the right, a part of the same "
       "torus, where many small ripples run across the grooves.")


@figure("g9-hpri-torus", size=(FULL, 2.2), panels=2, share=False, ratios=(1.35, 1), alt=ALT)
def torus(a, b):
    show(a, paint(first, Camera(-62, 38), np.linspace(0, 1, 801), np.linspace(0, 1, 1201), pixels=400, tones=4, jump=0.25))
    show(b, paint(lambda x, y: second(x, y, 120), Camera(0, 38), np.linspace(-0.055, 0.055, 801), np.linspace(-0.2, 0.42, 801), pixels=320,
                  tones=4, jump=0.25))
