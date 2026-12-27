"""F14, Chapter 9, fig:rphf-invariant. The invariant tensor of a plane as a cup, followed by the flip.

The program checks that the tensor is invariant under the generators of D_4 or of Q_8, that the invariants are a line,
and that the flip multiplies it by 1 or by -1.
"""

import numpy as np

from mhb.figlib import FULL, figure

from _modules14 import flip
from _strings14 import strand, turn

FLIP = np.zeros((4, 4))
for i in range(2):
    for j in range(2):
        FLIP[2 * j + i, 2 * i + j] = 1
CASES = (
    ([np.array([[0, -1], [1, 0]]), np.array([[1, 0], [0, -1]])], np.array([1, 0, 0, 1]), 1),
    ([np.array([[1j, 0], [0, -1j]]), np.array([[0, -1], [1, 0]])], np.array([0, 1, -1, 0]), -1),
)
for gens, t, sign in CASES:
    eqs = np.vstack([np.kron(m, m) - np.eye(4) for m in gens])
    assert np.allclose(eqs @ t, 0) and np.linalg.matrix_rank(eqs) == 3 and (FLIP @ t == sign * t).all()

ALT = ("Two equations between pictures, with the names D_4 and Q_8 above them. In each one a bent strand is open below, "
       "and its two ends cross and go down to V and V. For D_4 this is equal to the bent strand without a crossing, with "
       "e_1 tensor e_1 plus e_2 tensor e_2 below it. For Q_8 it is equal to minus the bent strand without a crossing, "
       "with e_1 tensor e_2 minus e_2 tensor e_1 below it.")


@figure("f14-rphf-invariant", size=(FULL, 2.0), alt=ALT)
def invariant(a):
    def cup(x, crossed):
        y = 1.9
        strand(a, turn(x, x + 0.9, y, 0.55))
        if crossed:
            flip(a, x, x + 0.9, y, 0.8)
        else:
            for z in (x, x + 0.9):
                strand(a, [(z, y), (z, 0.8)])
        for z in (x, x + 0.9):
            strand(a, [(z, 0.8), (z, 0.55)])
            a.label((z, 0.55), "V", pos="below", size="small")

    def case(x, name, sign, formula):
        a.label((x + 1.75, 3.05), name, pos="center", size="small", color="accent")
        cup(x, True)
        a.label((x + 1.75, 1.5), "=" if sign > 0 else "= -", pos="center", size="small")
        cup(x + 2.6, False)
        a.label((x + 3.05, -0.35), formula, pos="center", size="small")

    case(0.6, "D_4", CASES[0][2], r"e_1 \otimes e_1 + e_2 \otimes e_2")
    case(7.2, "Q_8", CASES[1][2], r"e_1 \otimes e_2 - e_2 \otimes e_1")
