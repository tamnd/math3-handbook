"""G9, Chapter 8, fig:cobd-half. The middle form of S^2 x S^2 and of two copies of the complex projective plane.

(a) The form 2 x y in the basis of the two factors. The classes that extend over W = D^3 x S^2 are the multiples of the second one, the line
L = {x = 0}. (b) The form x^2 + y^2. The program checks that L is isotropic, the signatures 0 and 2 from the eigenvalues, and that the second
form is positive on each direction.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

QA = np.array([[0.0, 1.0], [1.0, 0.0]])
QB = np.eye(2)


def signature(q):
    e = np.linalg.eigvalsh(q)
    return int((e > 0).sum() - (e < 0).sum())


assert signature(QA) == 0 and signature(QB) == 2
L = np.array([0.0, 1.0])
assert np.allclose(L @ QA @ L, 0)
for t in np.linspace(0, math.pi, 37):
    u = np.array([math.cos(t), math.sin(t)])
    assert np.allclose(u @ QA @ u, math.sin(2 * t)) and u @ QB @ u > 0

ALT = ("Two planes with axes x and y. On the left, the first and the third quadrant are shaded and have the sign plus, the two other quadrants "
       "have the sign minus, and the vertical axis is a thick line L. On the right, the whole plane around the origin is shaded, with the "
       "sign plus and circles around the origin.")
B = 1.5


@figure("g9-cobd-half", size=(FULL, 2.0), panels=2, alt=ALT)
def half(a, b):
    for ax in (a, b):
        ax.view(-1.75, 1.95, -1.65, 1.95)
    for s in (1, -1):
        a.region([(0, 0), (s * B, 0), (s * B, s * B), (0, s * B)], color="series1", k=0.80)
    for c in (0.28, 0.9):
        for s in (1, -1):
            x = np.geomspace(c / 2 / B, B, 40)
            a.path([(s * v, s * c / 2 / v) for v in x], color="series1", width=0.8)
            a.path([(s * v, -s * c / 2 / v) for v in x], color="muted", width=0.8)
    b.region([(-B, -B), (B, -B), (B, B), (-B, B)], color="series1", k=0.80)
    for r in (0.5, 0.95, 1.4):
        b.circle((0, 0), r, color="series1", width=0.8)
    for ax in (a, b):
        ax.arrow((-1.6, 0), (1.75, 0), color="ink", width=0.5)
        ax.arrow((0, -1.6), (0, 1.75), color="ink", width=0.5)
        ax.label((1.75, 0), "x", pos="below", gap=3)
        ax.label((0, 1.75), "y", pos="right", gap=3)
    a.segment((0, -B), (0, B), color="series2", width=1.8)
    a.label((0, -B), "L", pos="below left", color="series2", gap=3)
    for x, y in ((1, 1), (-1, -1)):
        a.label((1.1 * x, 1.1 * y), "+", pos="center", color="series1")
        a.label((1.1 * x, -1.1 * y), "-", pos="center", color="ink")
    b.label((0.52, 0.52), "+", pos="center", color="series1")
