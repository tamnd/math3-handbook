"""A2, Chapter 6, fig:jor-chain-basis. The chain basis of ex:jor-chains for N = A - 2I.

The chain of e_1 is N^2 e_1 = (1, 0, 1, 2), N e_1 = (0, -1, 0, -1), e_1, of length 3, and the chain of e_4 has
length 1. Each arrow is one step of N. The two first vectors lie in ker N. The method: the program checks the chain
with integer matrices and draws each vector as a dot.
"""

import numpy as np

from mhb.figlib import WIDE, figure

A = np.array([[2, -1, 0, 0], [-1, 2, 1, 0], [0, -1, 2, 0], [-1, -2, 1, 2]])
N = A - 2 * np.eye(4, dtype=int)
E1, E4 = np.eye(4, dtype=int)[0], np.eye(4, dtype=int)[3]
assert (N @ E1 == [0, -1, 0, -1]).all() and (N @ N @ E1 == [1, 0, 1, 2]).all()
assert not (N @ N @ N).any() and not (N @ E4).any()
assert np.linalg.matrix_rank(np.column_stack([N @ N @ E1, N @ E1, E1, E4])) == 4

ALT = ("Two rows of dots joined by arrows labelled N. The first row: e1, then N e1, then N squared e1, then 0. "
       "The second row: e4, then 0. A shaded box marked ker N holds N squared e1 and e4.")


@figure("a2-jor-chain-basis", size=(WIDE, 1.7), alt=ALT)
def chain_basis(c):
    c.region([(-0.45, -1.55), (0.45, -1.55), (0.45, 0.45), (-0.45, 0.45)], color="accent", edge="accent")
    c.label((0, 0.45), r"\ker N", pos="above", gap=4, color="accent")
    row1 = [(0, 0, r"N^2e_1"), (1.7, 0, r"Ne_1"), (3.4, 0, r"e_1")]
    for x, y, lab in row1:
        c.point((x, y), label=lab, pos="below", r=2.2)
    c.point((0, -1.1), label="e_4", pos="below", r=2.2)
    for (xa, ya, _), (xb, yb, _) in zip(row1[1:], row1[:-1]):
        c.arrow((xa - 0.15, ya), (xb + 0.15, yb), label="N", pos="above", at=0.5)
    c.arrow((-0.15, 0), (-1.4, 0), label="N", pos="above", at=0.5)
    c.arrow((-0.15, -1.1), (-1.4, -1.1), label="N", pos="above", at=0.5)
    c.label((-1.55, 0), "0", pos="left")
    c.label((-1.55, -1.1), "0", pos="left")
