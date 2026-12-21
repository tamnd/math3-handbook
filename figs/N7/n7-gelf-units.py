"""N7, Chapter 11, fig:gelf-units. A ball of invertible matrices that touches the non-invertible ones.

The plane of the real symmetric matrices [[2 + s, t], [t, 1 + s]] in the complex 2 x 2 matrices with the operator
norm. For a = diag(2, 1), the norm of a^{-1} is 1, and the difference [[s, t], [t, s]] has the norm |s| + |t|, so
the ball of part 2 of prop:gelf-units-open is the square |s| + |t| < 1. The matrices that are not invertible form
the curve (2 + s)(1 + s) = t^2, with the two branches s = (-3 +- sqrt(1 + 4 t^2)) / 2. The right branch touches the
square at the corner (-1, 0). The program checks the norm formula, that every sampled matrix in the square is
invertible, and that the curve stays out of the open square.
"""

import math

import numpy as np

from mhb.figlib import figure

TMAX = 1.8
_rng = np.random.default_rng(3)
for _ in range(200):
    s, t = _rng.uniform(-1, 1, 2)
    d = np.array([[s, t], [t, s]])
    assert abs(np.linalg.norm(d, 2) - (abs(s) + abs(t))) < 1e-12
    if abs(s) + abs(t) < 1:
        assert abs(np.linalg.det(np.diag([2.0, 1.0]) + d)) > 1e-12
assert np.linalg.norm(np.linalg.inv(np.diag([2.0, 1.0])), 2) == 1.0
TS = np.linspace(-TMAX, TMAX, 241)
RIGHT = [((-3 + math.sqrt(1 + 4 * t * t)) / 2, t) for t in TS]
LEFT = [((-3 - math.sqrt(1 + 4 * t * t)) / 2, t) for t in TS]
assert all(abs((2 + s) * (1 + s) - t * t) < 1e-12 for s, t in RIGHT + LEFT)
assert all(abs(s) + abs(t) >= 1 - 1e-12 for s, t in RIGHT + LEFT)

ALT = ("The s t plane. A shaded square with corners (1, 0), (0, 1), (-1, 0) and (0, -1) is centred at the origin, "
       "which is marked a. Two curves form the set where the matrix is not invertible: the right one opens to the "
       "right and passes through (-1, 0), touching the square only at that corner; the left one lies to the left "
       "of s = -2.")


@figure("n7-gelf-units", size=(3.2, 2.4), aspect="equal", alt=ALT)
def units(c):
    c.view(-3.3, 1.6, -TMAX - 0.1, TMAX + 0.4)
    c.axes(-3.2, 1.3, -TMAX, TMAX, xlabel="s", ylabel="t", xticks=[1], yticks=[-1, 1], bare=("y-1",), over=0.25,
           zero="")
    c.region([(1, 0), (0, 1), (-1, 0), (0, -1)], color="series1", edge="series1")
    c.curve(RIGHT, color="series2")
    c.curve(LEFT, color="series2")
    c.point((0, 0), "a", pos="above right", color="ink")
    c.point((-1, 0), r=1.6, color="series2")
