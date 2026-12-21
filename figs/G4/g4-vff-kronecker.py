"""G4, Chapter 5, fig:vff-kronecker.

Two panels on the torus of revolution with the radii 2 and 0.75 (@eq:smf-torus). Each shows the integral curve
t -> (u, v) = (t, alpha t) of the field d/du + alpha d/dv from the point (0, 0). (a) alpha = 2/3 for t in [0, 6 pi]:
the curve closes after three turns around the axis and two turns around the tube. (b) alpha = sqrt 2 for t in
[0, 60]: the curve does not close, and it starts to cover the torus.

The program checks that the curve of (a) returns to its start at t = 6 pi and not earlier at a multiple of 2 pi,
and that the curve of (b) does not come back within 0.01 to its start, measured in the angles, at the times
2 pi k for k = 1, ..., 9.
"""

import math

import numpy as np

from g4kit import Scene, grid, torus
from mhb.figlib import FULL, figure


def angle_gap(x):
    """The distance of the angle x from the nearest multiple of 2 pi."""
    return abs((x + math.pi) % (2 * math.pi) - math.pi)


A1, A2 = 2 / 3, math.sqrt(2)
assert angle_gap(A1 * 6 * math.pi) < 1e-12
assert all(angle_gap(A1 * 2 * math.pi * k) > 1 for k in (1, 2))
assert min(angle_gap(A2 * 2 * math.pi * k) for k in range(1, 10)) > 0.01
C1 = [torus(t, A1 * t) for t in np.linspace(0, 6 * math.pi, 1201)]
C2 = [torus(t, A2 * t) for t in np.linspace(0, 60, 6001)]
assert np.linalg.norm(C1[-1] - C1[0]) < 1e-9
T = grid(torus, 0, 2 * math.pi, 0, 2 * math.pi, 48, 24)
ALT = ("Two doughnuts. On the left, one closed curve winds three times around the doughnut and twice around its "
       "tube. On the right, one curve winds many times around and does not close; its turns begin to cover the "
       "surface.")


def back(ax, i, j):
    """True for the face (i, j) of T whose outer normal points well away from the eye: it is hidden."""
    nu, nv = T.shape[0] - 1, T.shape[1] - 1
    u, v = (i + 0.5) * 2 * math.pi / nu, (j + 0.5) * 2 * math.pi / nv
    n = np.array([math.cos(v) * math.cos(u), math.cos(v) * math.sin(u), math.sin(v)])
    return float(n @ ax.camera.eye) < -0.2


@figure("g4-vff-kronecker", size=(FULL, 2.0), panels=2, view=(-60, 35), share=True, alt=ALT)
def kronecker(a, b):
    for ax, c, lab in ((a, C1, r"\alpha = 2/3"), (b, C2, r"\alpha = \sqrt{2}")):
        s = Scene(ax)
        s.surface(T, color="muted", edge="muted", width=0.04, k=(0.7, 0.92), skip=lambda i, j: back(ax, i, j))
        s.curve(np.array(c[::3] if c is C1 else c[::6]) * 1.0, color="series1", width=0.8, bias=0.3)
        s.dot(torus(0, 0), r=0.06)
        s.draw()
        ax.label((0, -2.75, -0.8), lab, pos="below")
