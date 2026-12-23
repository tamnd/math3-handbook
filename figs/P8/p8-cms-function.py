"""P8, Chapter 3, fig:cms-function. A set of Gaussian measure 1/2 in the plane and two of its neighborhoods.

The set A is the union of three discs, so A_t is the union of the discs with radii larger by t. The program computes
the measures of A, A_(1/2) and A_1 on a fine grid and checks the values of the caption.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure, tint

DISCS = ((-0.75, -0.25, 1.01), (0.65, 0.75, 0.67), (0.8, -1.0, 0.51))
W = 5.0


def measure(t, m=2000):
    x = -W + 2 * W * (np.arange(m) + 0.5) / m
    p = np.exp(-x * x / 2) / math.sqrt(2 * math.pi) * (2 * W / m)
    inside = np.zeros((m, m), dtype=bool)
    for a, b, r in DISCS:
        inside |= (x[:, None] - a) ** 2 + (x[None, :] - b) ** 2 < (r + t) ** 2
    return float(p @ inside @ p)


VALUES = [measure(t) for t in (0, 0.5, 1)]
for got, want in zip(VALUES, (0.50, 0.83, 0.95)):
    assert math.isclose(got, want, abs_tol=6e-3), VALUES
CLOUD = np.random.default_rng(5).standard_normal((400, 2))
SHOWN = [tuple(q) for q in CLOUD if np.all(np.abs(q) < 2.95)]

ALT = ("Three nested regions in the plane: a dark one made of three discs that touch each other, a band around it, "
       "and a lighter band outside. A cloud of 400 points is around the origin, and only a few points are outside "
       "all the regions.")


@figure("p8-cms-function", size=(0.62 * FULL, 2.1), alt=ALT)
def function(c):
    c.view(-3, 3, -3, 3)
    for t, k in ((1, 0.88), (0.5, 0.72), (0, 0.45)):
        for a, b, r in DISCS:
            s = np.linspace(0, 2 * math.pi, 91)[:-1]
            c.polygon([(a + (r + t) * math.cos(v), b + (r + t) * math.sin(v)) for v in s], fill=tint("accent", k),
                      color=None)
    for q in SHOWN:
        c.point(q, color="ink", r=0.5)
    c.label((-0.75, -0.25), "A", pos="center", halo=True)
    c.label((-0.9, 1.0), "A_{1/2}", pos="center", halo=True, size="footnotesize")
    c.label((-0.9, 1.5), "A_1", pos="center", halo=True, size="footnotesize")
