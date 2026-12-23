"""G12, Chapter 8, fig:mtor-kronecker.

The first 200 powers of t = (exp(2 pi i x_1), exp(2 pi i x_2)) in the unit square, for x = (sqrt 2, sqrt 3) and for
x = (sqrt 2, sqrt 2 + 1/2).

The program checks that the points on the right satisfy 2 x_1 - 2 x_2 in Z, so that they lie on two closed curves, and
that each square of a 6 by 6 grid contains a point on the left.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

N = np.arange(1, 201)[:, None]
L = (N * [math.sqrt(2), math.sqrt(3)]) % 1
R = (N * [math.sqrt(2), math.sqrt(2) + 0.5]) % 1
assert len({(int(6 * a), int(6 * b)) for a, b in L}) == 36
D = 2 * (R[:, 0] - R[:, 1])
assert np.allclose(D, np.round(D)) and len({int(round(d)) % 2 for d in D}) == 2
ALT = ("Two squares with 200 dots each. On the left the dots fill the square evenly. On the right they lie on the "
       "diagonal and on a second line of the same direction.")


@figure("g12-mtor-kronecker", size=(FULL, 2.7), panels=2, alt=ALT)
def picture(l, r):
    for a, b in (((0, 0), (1, 1)), ((0, 0.5), (0.5, 1)), ((0.5, 0), (1, 0.5))):
        r.path([a, b], color="muted", width=0.5)
    for c, p in ((l, L), (r, R)):
        c.path([(0, 0), (1, 0), (1, 1), (0, 1)], closed=True, color="ink", width=0.8)
        c.scatter(p, color="accent", r=1.1)
    l.caption, r.caption = r"$x = (\sqrt2, \sqrt3)$", r"$x = (\sqrt2, \sqrt2 + \frac12)$"
