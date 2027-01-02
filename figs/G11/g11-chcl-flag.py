"""G11, Chapter 5, fig:chcl-flag. The tower of Fl_3 over CP^2, with the fibre CP^1.

A point of Fl_3 is a list (L_1, L_2, L_3) of orthogonal lines in C^3. The map to L_1 has the fibre P(L_1^perp), a projective
line, and L_3 is then determined. The classes 1, x_1, x_1^2 of the base and 1, x_2 of the fibre give the basis of six
staircase monomials. The program checks that 3 * 2 = 3! and that the products are the staircase monomials with a_1 <= 2,
a_2 <= 1.
"""

import itertools
import math

import numpy as np

from mhb.figlib import FULL, figure

BASE, FIBRE = [0, 1, 2], [0, 1]
PROD = sorted(itertools.product(BASE, FIBRE))
assert len(PROD) == math.factorial(3)
assert PROD == sorted(a for a in itertools.product(range(3), range(2)))

TOP, BOT, FIB = np.array([0.0, 1.4]), np.array([0.0, -1.2]), np.array([-6.2, 1.4])

ALT = ("A diagram with three spaces. At the top in the middle is Fl 3, the set of lists L 1, L 2, L 3 of orthogonal lines. "
       "An arrow goes down to C P 2, the set of lines L 1, and it is marked: forget L 2 and L 3. At the top left is the fibre, "
       "the projective line of the lines L 2 in the plane orthogonal to L 1, with an arrow to Fl 3 marked: fibre. Below the fibre the classes "
       "1 and x 2 are written, and to the right of C P 2 the classes 1, x 1 and x 1 squared.")


@figure("g11-chcl-flag", size=(FULL, 2.1), alt=ALT)
def flag(a):
    a.label(TOP, r"\operatorname{Fl}_3 \ni (L_1, L_2, L_3)", pos="center")
    a.label(BOT, r"\mathbb{C}P^2 \ni L_1", pos="center")
    a.label(FIB, r"P(L_1^\perp) \cong \mathbb{C}P^1 \ni L_2", pos="center")
    a.arrow(TOP + (0, -0.45), BOT + (0, 0.45), color="series1", width=1.0)
    a.label((0.15, 0.1), r"\text{forget } L_2, L_3", pos="right", color="series1", gap=4)
    a.arrow(FIB + (2.3, 0), TOP + (-2.0, 0), color="series1", width=1.0)
    a.label((FIB + TOP) / 2 + (0.15, 0), r"\text{fibre}", pos="above", color="series1", gap=4)
    a.label(FIB + (0, -0.55), r"1, \ x_2", pos="below", color="series2", gap=2)
    a.label(BOT + (0.9, 0), r"1, \ x_1, \ x_1^2", pos="right", color="series2", gap=4)

