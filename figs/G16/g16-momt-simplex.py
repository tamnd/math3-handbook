"""G16, Chapter 5, fig:momt-simplex. The image of the projective plane under the moment map of T^2.

mu([z_0 : z_1 : z_2]) = pi (|z_1|^2, |z_2|^2) / |z|^2. The program asserts the three corners, that 500 random points go
into the triangle, and that the points with one coordinate 0 go to one edge each.
"""

import math

import numpy as np

from mhb.figlib import figure, style

P = math.pi


def mu(z):
    s = np.abs(z) ** 2
    return P * s[1:] / s.sum()


CORNERS = [mu(np.eye(3)[j]) for j in range(3)]
assert np.allclose(CORNERS, [(0, 0), (P, 0), (0, P)])
rng = np.random.default_rng(1)
for _ in range(500):
    z = rng.normal(size=3) + 1j * rng.normal(size=3)
    x, y = mu(z)
    assert x > 0 and y > 0 and x + y < P
    for j, on in ((0, lambda q: math.isclose(q.sum(), P)), (1, lambda q: q[0] == 0), (2, lambda q: q[1] == 0)):
        w = z.copy()
        w[j] = 0
        assert on(mu(w))

ALT = ("A shaded triangle with a right angle at the lower left. Its corners are labeled with the points [1:0:0] at "
       "the right angle, [0:1:0] at the right and [0:0:1] at the top, and its edges with z 1 = 0, z 2 = 0 and "
       "z 0 = 0. A dot inside has the label T 2, and a dot on the long edge has the label S 1.")


@figure("g16-momt-simplex", size=(3.7, 2.7), alt=ALT)
def draw(c):
    c.region(CORNERS, color="series1", k=0.82)
    c.path([(P, 0), (3.95, 0)], color="ink", width=style.AXIS, arrow="->")
    c.path([(0, P), (0, 3.8)], color="ink", width=style.AXIS, arrow="->")
    c.path(CORNERS, color="series1", width=1.4, closed=True)
    c.label((0, -0.02), "[1:0:0]", pos="below", size="footnotesize")
    c.label((P, -0.02), "[0:1:0]", pos="below", size="footnotesize")
    c.label((0, P), "[0:0:1]", pos="left", size="footnotesize")
    c.label((P / 2, 0), "z_2 = 0", pos="below", size="footnotesize", color="series1")
    c.label((0, P / 2), "z_1 = 0", pos="left", size="footnotesize", color="series1")
    c.label((0.32 * P, 0.68 * P), "z_0 = 0", pos="above right", size="footnotesize", color="series1")
    for q in CORNERS:
        c.point(q, color="ink", r=2.2)
    inner, edge = mu(np.array([1.2, 1, 1])), mu(np.array([0, 1.25, 1]))
    c.point(inner, "T^2", pos="right", color="series2", r=2.2)
    c.point(edge, "S^1", pos="above right", color="series2", r=2.2)
