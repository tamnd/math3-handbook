"""F6, Chapter 2, fig:fnt-double-dual. The map V → V^{**} is natural.

The square has a linear map A: V → W on top, its double dual A'': V^{**} → W^{**} below, and the evaluation maps
E_V and E_W down the sides, with E_V(v)(φ) = φ(v). Naturality says A'' ∘ E_V = E_W ∘ A. The program takes
V = Q^2, W = Q^3 and a 3 × 2 matrix A, and checks that both paths send each test vector v to the same functional on
W^*: for every φ in a grid of functionals, A''(E_V(v))(φ) = E_V(v)(A' φ) = (A^T φ)(v), and E_W(A v)(φ) = φ(A v).
"""

from fractions import Fraction as Q
from itertools import product

import numpy as np

from mhb.figlib import FULL, figure

from _f6 import Diagram

A = np.array([[Q(1), Q(-2)], [Q(1, 3), Q(0)], [Q(2), Q(5)]], dtype=object)


def ev(v):
    return lambda phi: phi @ v


def double_dual(A, xi):
    """A''(ξ) = ξ ∘ A', for ξ a functional on V^*."""
    return lambda phi: xi(A.T @ phi)


grid = [Q(-1), Q(0), Q(1, 2), Q(3)]
for v in product(grid, repeat=2):
    v = np.array(v, dtype=object)
    lhs, rhs = double_dual(A, ev(v)), ev(A @ v)
    for phi in product(grid, repeat=3):
        phi = np.array(phi, dtype=object)
        assert lhs(phi) == rhs(phi)

ALT = ("A commutative square: V to W by A on top, V double star to W double star by A double prime below, and the "
       "evaluation maps E V and E W going down the sides.")


@figure("f6-fnt-double-dual", size=(FULL, 1.4), alt=ALT)
def double_dual_square(c):
    d = Diagram(c)
    d.obj("V", (0.0, 1.0))
    d.obj("W", (2.0, 1.0))
    d.obj("V**", (0.0, 0.0), "V^{**}")
    d.obj("W**", (2.0, 0.0), "W^{**}")
    d.arr("V", "W", "A")
    d.arr("V**", "W**", "A''", side="right")
    d.arr("V", "V**", r"E_V", side="right", color="accent")
    d.arr("W", "W**", r"E_W", side="left", color="accent")
