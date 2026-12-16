"""G3, Chapter 11, fig:msf-enneper.

Enneper's surface x(u, v) = (u - u^3/3 + u v^2, v - v^3/3 + v u^2, u^2 - v^2) of def:msf-enneper on the discs
u^2 + v^2 <= 1.5^2 (left) and u^2 + v^2 <= 2.4^2 (right), in polar coordinates. On the right the two curves where the
surface passes through itself are drawn.

The method: the program checks E = G = (1 + u^2 + v^2)^2 and F = 0 at some points, and that x is twice the map of
ex:msf-enneper-data at (u, -v). The first coordinate is 0 when u^2 = 3(1 + v^2), and then x(u, v) = x(-u, v); the
second is 0 when v^2 = 3(1 + u^2), and then x(u, v) = x(u, -v). These two curves of points with r^2 >= 3 are the
double curves. On the smaller disc the program checks on a sample of points that points of the disc more than 0.1
apart have images more than 0.02 apart.
"""

import math

import numpy as np

from g3kit import Scene, partials
from mhb.figlib import FULL, figure


def enn(u, v):
    return np.array([u - u ** 3 / 3 + u * v * v, v - v ** 3 / 3 + v * u * u, u * u - v * v])


def data(u, v):
    return 0.5 * np.array([u - u ** 3 / 3 + u * v * v, -v + v ** 3 / 3 - u * u * v, u * u - v * v])


for u, v in ((0.3, -1.0), (2.0, 0.4), (-1.5, 1.1)):
    xu, xv = partials(enn, u, v)
    w = (1 + u * u + v * v) ** 2
    assert abs(xu @ xu - w) < 1e-6 and abs(xv @ xv - w) < 1e-6 and abs(xu @ xv) < 1e-6
    assert np.linalg.norm(enn(u, v) - 2 * data(u, -v)) < 1e-12
for v in np.linspace(-0.8, 0.8, 9):
    u = math.sqrt(3 * (1 + v * v))
    assert np.linalg.norm(enn(u, v) - enn(-u, v)) < 1e-12 and np.linalg.norm(enn(v, u) - enn(v, -u)) < 1e-12
rs, ts = np.meshgrid(np.linspace(0, 1.5, 31), np.linspace(0, 2 * math.pi, 120, endpoint=False))
UV = np.unique(np.round(np.c_[(rs * np.cos(ts)).ravel(), (rs * np.sin(ts)).ravel()], 12), axis=0)
X = np.array([enn(u, v) for u, v in UV])
dp = np.linalg.norm(UV[:, None, :] - UV[None, :, :], axis=2)
dx = np.linalg.norm(X[:, None, :] - X[None, :, :], axis=2)
assert dx[dp > 0.1].min() > 0.02


def polar(R, nr, nt):
    return np.array([[enn(r * math.cos(t), r * math.sin(t)) for t in np.linspace(0, 2 * math.pi, nt + 1)]
                     for r in np.linspace(0, R, nr + 1)])


VMAX = math.sqrt((2.4 ** 2 - 3) / 4)
ALT = ("Two panels. Left: a saddle shaped disc whose edge goes up and down twice, like a curled potato chip. Right: "
       "a larger part of the same surface, whose four lobes fold over and pass through each other along two black "
       "curves.")


@figure("g3-msf-enneper", size=(FULL, 2.2), panels=2, share=False, view=(-50, 25), alt=ALT)
def enneper(a, b):
    s = Scene(a)
    s.surface(polar(1.5, 12, 64), color="accent", edge="accent", width=0.04, k=(0.2, 0.85))
    s.draw()
    s = Scene(b)
    s.surface(polar(2.4, 24, 96), color="accent", edge="accent", width=0.04, k=(0.2, 0.85))
    vs = np.linspace(-VMAX, VMAX, 41)
    for sg in (1, -1):
        s.curve([enn(sg * math.sqrt(3 * (1 + v * v)), v) for v in vs], color="ink", width=1.0, bias=0.03)
        s.curve([enn(v, sg * math.sqrt(3 * (1 + v * v))) for v in vs], color="ink", width=1.0, bias=0.03)
    s.draw()
