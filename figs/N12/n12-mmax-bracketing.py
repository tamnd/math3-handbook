"""N12, Chapter 9, fig:mmax-bracketing. Dirichlet and Neumann conditions on the cuts of the unit square.

The unit square cut into the four squares R_1, ..., R_4 of side 1/2. (a) The Dirichlet condition on the cuts and on
the boundary, drawn thick. (b) No condition on the cuts or the boundary, drawn dashed. The program checks the
counts of ex:mmax-four-squares at lambda = 100: N_D = 4, N = 6, the Neumann count of the square 13, and N_N = 16.
"""

import math

from mhb.figlib import FULL, figure


def count(side, lam, start):
    s = (math.pi / side) ** 2
    return sum(1 for j in range(start, 40) for k in range(start, 40) if s * (j * j + k * k) < lam)


assert 4 * count(0.5, 100, 1) == 4 and count(1, 100, 1) == 6
assert count(1, 100, 0) == 13 and 4 * count(0.5, 100, 0) == 16

ALT = ("Two panels, each the unit square cut by a horizontal and a vertical line through its centre into four "
       "squares R_1 to R_4. Left: the boundary and both cuts are thick lines, the Dirichlet condition. Right: "
       "the boundary and both cuts are dashed lines, with no condition.")

LINES = [((0, 0), (1, 0)), ((1, 0), (1, 1)), ((1, 1), (0, 1)), ((0, 1), (0, 0)),
         ((0.5, 0), (0.5, 1)), ((0, 0.5), (1, 0.5))]
CENTRES = [(0.25, 0.25), (0.75, 0.25), (0.25, 0.75), (0.75, 0.75)]


@figure("n12-mmax-bracketing", size=(FULL, 2.0), panels=2, aspect="equal", share=False, alt=ALT)
def bracketing(a, b):
    for p, q in LINES:
        a.segment(p, q, color="series1", width=1.6)
        b.segment(p, q, color="series2", width=0.8, dash="dashed")
    for i, c in enumerate(CENTRES, 1):
        a.label(c, f"R_{i}", pos="center", size="scriptsize")
        b.label(c, f"R_{i}", pos="center", size="scriptsize")
    a.caption = r"Dirichlet: $N_D(\lambda)$"
    b.caption = r"Neumann: $N_N(\lambda)$"
