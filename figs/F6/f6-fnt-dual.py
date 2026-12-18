"""F6, Chapter 2, fig:fnt-dual. The dual space as a functor that reverses arrows.

Top row: linear maps A: U → V and B: V → W. Bottom row: their duals A': V^* → U^* and B': W^* → V^*, which go the
other way, and (B ∘ A)' = A' ∘ B'. In the bases of K^n and the dual bases, the dual map has the transposed matrix.
The program checks (BA)^T = A^T B^T and the defining property (A' φ)(u) = φ(A u) for a 3 × 2 matrix A and a 2 × 3
matrix B over the rationals, on many vectors and functionals.
"""

from fractions import Fraction as Q
from itertools import product

import numpy as np

from mhb.figlib import FULL, figure

from _f6 import Diagram

A = np.array([[Q(1), Q(2)], [Q(0), Q(-1)], [Q(3), Q(1, 2)]], dtype=object)    # U = Q^2 -> V = Q^3
B = np.array([[Q(2), Q(0), Q(1)], [Q(-1), Q(1), Q(0)]], dtype=object)        # V = Q^3 -> W = Q^2
assert ((B @ A).T == A.T @ B.T).all()
for u in product([Q(-1), Q(0), Q(2, 3)], repeat=2):
    u = np.array(u, dtype=object)
    for phi in product([Q(1), Q(0), Q(-3)], repeat=3):
        phi = np.array(phi, dtype=object)
        assert (A.T @ phi) @ u == phi @ (A @ u)            # (A' φ)(u) = φ(A u)

ALT = ("Two rows. Top: U, arrow A, V, arrow B, W, with a bent arrow B A from U to W. Bottom: U star, V star, W star, "
       "with arrows A prime from V star to U star and B prime from W star to V star, pointing left, and a bent arrow "
       "A prime B prime from W star to U star.")


@figure("f6-fnt-dual", size=(FULL, 1.7), alt=ALT)
def dual(c):
    d = Diagram(c)
    for k, n in enumerate("UVW"):
        d.obj(n, (1.6 * k, 1.0))
        d.obj(n + "*", (1.6 * k, -0.4), n + "^*")
    d.arr("U", "V", "A")
    d.arr("V", "W", "B")
    d.arr("U", "W", "BA", bend=0.25)
    d.arr("V*", "U*", "A'", side="right", color="accent")
    d.arr("W*", "V*", "B'", side="right", color="accent")
    d.arr("W*", "U*", r"(BA)' = A' B'", bend=0.25, side="left", color="accent")
