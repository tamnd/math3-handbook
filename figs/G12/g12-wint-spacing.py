"""G12, Chapter 9, fig:wint-spacing.

The 20 eigenvalues of one random matrix of U(20) beside 20 independent random points of the circle.

The program checks the mean of the smallest gap over 400 samples: for the independent points it is 2 pi/400, and for the
eigenvalues it is more than four times as large.
"""

import math

import numpy as np

from _wint import random_unitary
from mhb.figlib import FULL, figure

N = 20
rng = np.random.default_rng(2)


def angles(kind):
    if kind == "unitary":
        return np.sort(np.angle(np.linalg.eigvals(random_unitary(rng, N))) % (2 * math.pi))
    return np.sort(rng.uniform(0, 2 * math.pi, N))


def smallest(t):
    return np.diff(np.append(t, t[0] + 2 * math.pi)).min()


FIRST = {k: angles(k) for k in ("unitary", "independent")}
u, v = (np.mean([smallest(angles(k)) for _ in range(400)]) for k in FIRST)
assert abs(v / (2 * math.pi / N ** 2) - 1) < 0.15 and u > 4 * v
ALT = ("Two circles with 20 dots each. On the first one the dots have similar distances. On the second one some dots nearly "
       "touch and there are large empty arcs.")


@figure("g12-wint-spacing", size=(0.95 * FULL, 2.5), panels=2, alt=ALT)
def picture(l, r):
    for c, k in ((l, "unitary"), (r, "independent")):
        c.circle((0, 0), 1, color="muted", width=0.7)
        for t in FIRST[k]:
            c.point((math.cos(t), math.sin(t)), color="accent", r=2.0)
    l.caption, r.caption = "eigenvalues of a matrix of $U(20)$", "independent points"
