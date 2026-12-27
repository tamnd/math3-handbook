"""N24, Chapter 5, fig:layr-ellipse. The ellipse (2 cos t, sin t) with 32 nodes and level lines of e^x cos y.

The level line of the value c is x = log(c / cos y). The program solves the system of Section 5.1 with the 32 nodes and
checks the error 3.8e-6 at the point (.5, .3).
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

N = 32
T = 2 * np.pi * np.arange(N) / N
_A = -2 / N / (5 - 3 * np.cos(T[:, None] + T[None, :])) - 0.5 * np.eye(N)
_phi = np.linalg.solve(_A, np.exp(2 * np.cos(T)) * np.cos(np.sin(T)))
_dx, _dy = 0.5 - 2 * np.cos(T), 0.3 - np.sin(T)
_u = ((_dx * np.cos(T) + _dy * 2 * np.sin(T)) / (2 * np.pi * (_dx ** 2 + _dy ** 2)) * _phi).sum() * 2 * np.pi / N
assert abs(abs(_u - math.exp(0.5) * math.cos(0.3)) / 3.79e-6 - 1) < 0.01

LEVELS = (0.2, 0.35, 0.6, 1.0, 1.7, 2.8, 4.5)
PATHS = {}
for _c in LEVELS:
    _pts = [(math.log(_c / math.cos(y)), y) for y in np.linspace(-1, 1, 4001)]
    _pts = [p for p in _pts if (p[0] / 2) ** 2 + p[1] ** 2 < 1]
    PATHS[_c] = _pts[::40] + _pts[-1:]
    assert all(abs(math.exp(x) * math.cos(y) - _c) < 1e-12 for x, y in PATHS[_c]) and len(PATHS[_c]) > 20

ALT = ("An ellipse with the half axes 2 and 1. On it are 32 dots, closer together near the ends of the long axis. Inside "
       "are seven level lines, which go from the lower to the upper part of the ellipse and bend to the right at both "
       "ends. Their values rise from .2 on the left to 4.5 on the right.")


@figure("n24-layr-ellipse", size=(FULL * 0.8, 2.5), alt=ALT)
def ellipse(c):
    for v, pts in PATHS.items():
        c.curve(pts, color="series1", width=0.8)
        c.label((math.log(v), 0), f"{v:g}".removeprefix("0"), pos="center", size="scriptsize", color="series1", halo=True)
    c.curve([(2 * math.cos(s), math.sin(s)) for s in np.linspace(0, 2 * math.pi, 181)], color="ink", width=1.2)
    c.points([(2 * math.cos(t), math.sin(t)) for t in T], color="ink", r=1.8)
