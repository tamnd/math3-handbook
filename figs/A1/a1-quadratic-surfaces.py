"""A1, Chapter 12, fig:quadratic-surfaces. The graph of the energy x^T S x: a bowl, a saddle, a trough.

(a) S = [[2, 1], [1, 2]], positive definite: f = 2x^2 + 2xy + 2y^2, a bowl. (b) S = [[1, 0], [0, -1]], indefinite:
f = x^2 - y^2, a saddle. (c) S = [[1, 1], [1, 1]], positive semidefinite: f = (x + y)^2, a trough that is flat along
the line y = -x. The method: the program checks each f against x^T S x at random points and draws the graph over
[-1, 1]^2 by the painter's method (c12kit.surface), the cells tinted by height.
"""

import numpy as np
from c12kit import eig_sym, surface

from mhb.figlib import FULL, figure

CASES = [
    (np.array([[2, 1], [1, 2]]), lambda x, y: 2 * x * x + 2 * x * y + 2 * y * y, "bowl: positive definite"),
    (np.array([[1, 0], [0, -1]]), lambda x, y: x * x - y * y, "saddle: indefinite"),
    (np.array([[1, 1], [1, 1]]), lambda x, y: (x + y) ** 2, "trough: semidefinite"),
]
rng = np.random.default_rng(12)
for S, f, _ in CASES:
    for x, y in rng.uniform(-1, 1, (20, 2)):
        v = np.array([x, y])
        assert abs(v @ S @ v - f(x, y)) < 1e-12
assert all(eig_sym(CASES[0][0])[0] > 0) and np.allclose(eig_sym(CASES[2][0])[0], (2, 0))
ALT = ("Three surfaces over a square: a bowl that rises in every direction, a saddle that rises in one direction and "
       "falls in the other, and a trough that is flat along one line.")


@figure("a1-quadratic-surfaces", size=(FULL, 2.0), panels=3, view=(-58, 24), alt=ALT)
def surfaces(a, b, c):
    for k, (S, f, cap) in zip((a, b, c), CASES):
        k.camera.target = np.zeros(3)
        surface(k, lambda x, y, f=f: 0.3 * f(x, y), k.camera, n=16, k_lo=0.9, k_hi=0.4)
        k.caption = cap
