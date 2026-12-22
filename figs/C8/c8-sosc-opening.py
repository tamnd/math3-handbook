"""C8, Chapter 4, fig:sosc-opening. The two normal modes of the double pendulum.

The shapes come from alg:sosc-normal-modes for T_0 = [[2, 1], [1, 1]], U_0 = diag(2, 1). Each panel shows seven
positions, at nu t = 0, 30, ..., 180 degrees, of theta = A cos(nu t) (1, w) with w = +-sqrt 2. The angle A is
enlarged to 0.32 for the picture. The program asserts the two frequencies and the two ratios.
"""

import math

import numpy as np
from sosckit import DOUBLE, modes

from mhb.figlib import figure, style

LAM, S = modes(*DOUBLE)
assert np.max(np.abs(np.sqrt(LAM) - [0.765367, 1.847759])) < 5e-7
W = [S[k][1] / S[k][0] for k in (0, 1)]
assert abs(W[0] - math.sqrt(2)) < 1e-12 and abs(W[1] + math.sqrt(2)) < 1e-12
A = 0.32


def bobs(c, w):
    t1, t2 = A * c, A * c * w
    p = (math.sin(t1), -math.cos(t1))
    return p, (p[0] + math.sin(t2), p[1] - math.cos(t2))


ALT = ("Two panels, each with a double pendulum hanging from a short bar, drawn in seven positions. In the first, both "
       "rods lean to the same side, the lower one more, and the positions form a wide fan. In the second, the lower "
       "rod leans to the other side than the upper one, and the lower bobs stay near the middle.")


def draw(c, w, name):
    c.view(-1.25, 1.25, -2.62, 0.2)
    c.segment((-0.35, 0), (0.35, 0), color="ink", width=style.CURVE)
    for k in range(6, -1, -1):
        p, q = bobs(math.cos(k * math.pi / 6), w)
        col = "accent" if k == 0 else "muted"
        c.path([(0, 0), p, q], color=col, width=style.CURVE if k == 0 else style.CTRL)
        for z in (p, q):
            c.point(z, color=col, r=3.0 if k == 0 else 1.8)
    c.point((0, 0), color="ink", r=1.8)
    c.label((0, -2.16), name, pos="below", gap=2, size="footnotesize")


@figure("c8-sosc-opening", size=(5.0, 2.7), panels=2, alt=ALT)
def opening(a, b):
    draw(a, W[0], r"\nu_1 = 0.765367")
    draw(b, W[1], r"\nu_2 = 1.847759")
