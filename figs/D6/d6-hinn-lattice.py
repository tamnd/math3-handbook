"""D6, Chapter 3, fig:hinn-lattice. The lattice Lambda^2 with the orthonormal basis h_2, e_2.

Each element of Lambda^2 is stored by its coefficients at p_2 and p_11. The Hall inner product is
<f, g> = 2 a_2 b_2 + 2 a_11 b_11, since z_2 = z_11 = 2. The program checks that h_2 and e_2 are orthonormal, finds
the coordinates <v, h_2> and <v, e_2> of m_2, m_11, p_2 and p_11, checks that they are integers and that the norms
are 2, 1, 2, 2, and checks that the only lattice vectors of norm 1 are +-h_2 and +-e_2.
"""

from fractions import Fraction as Fr
from itertools import product

from mhb.figlib import FULL, figure, style

Z = {"2": 2, "11": 2}


def inner(f, g):
    return sum(Z[k] * f[k] * g[k] for k in Z)


H2 = {"2": Fr(1, 2), "11": Fr(1, 2)}
E2 = {"2": Fr(-1, 2), "11": Fr(1, 2)}
VEC = {"m_2": {"2": Fr(1), "11": Fr(0)}, "m_{11}": E2, "p_{11}": {"2": Fr(0), "11": Fr(1)}}
assert inner(H2, H2) == 1 and inner(E2, E2) == 1 and inner(H2, E2) == 0
COORD = {k: (inner(v, H2), inner(v, E2)) for k, v in VEC.items()}
assert COORD == {"m_2": (1, -1), "m_{11}": (0, 1), "p_{11}": (1, 1)}
assert [inner(v, v) for v in VEC.values()] == [2, 1, 2]
UNIT = [(a, b) for a, b in product(range(-2, 3), repeat=2) if a * a + b * b == 1]
assert sorted(UNIT) == [(-1, 0), (0, -1), (0, 1), (1, 0)]

U = 0.85  # length of a unit vector in cm

ALT = ("A square grid of dots, the lattice Lambda^2, with the vector h_2 pointing right and e_2 pointing up, both of "
       "length 1. A dashed circle of radius 1 passes through the four dots h_2, e_2, -h_2 and -e_2, the only "
       "vectors of norm 1. Further arrows show m_11 = e_2, m_2 = p_2 = h_2 - e_2 pointing down and right, and "
       "p_11 = h_2 + e_2 pointing up and right; the last two have norm 2.")


@figure("d6-hinn-lattice", size=(FULL * 0.5, 3.6), alt=ALT)
def lattice(c):
    for a, b in product(range(-2, 3), repeat=2):
        c.point((a * U, b * U), color="muted", r=1.2)
    c.circle((0, 0), U, color="muted", width=style.CONSTR, dash="dashed")
    for a, b in UNIT:
        c.point((a * U, b * U), color="accent", r=2.4)
    c.arrow((0, 0), (U, 0), label="h_2", pos="right")
    c.arrow((0, 0), (0, U), label="e_2 = m_{11}", pos="above")
    x, y = COORD["m_2"]
    c.arrow((0, 0), (x * U, y * U), color="accent", label="m_2 = p_2", pos="below right")
    x, y = COORD["p_{11}"]
    c.arrow((0, 0), (x * U, y * U), color="accent", label="p_{11}", pos="above right")
