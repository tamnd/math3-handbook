"""F6, Chapter 2, fig:fnt-determinant. The determinant is a natural transformation from GL_2 to the units.

Both GL_2 and the group of units are functors from CRing to Grp. For the ring homomorphism f: Z → Z/5 the square
det ∘ GL_2(f) = f^× ∘ det commutes: reducing the entries mod 5 and then taking the determinant gives the same unit
as taking the determinant in Z and then reducing it. The program checks this for every matrix of GL_2(Z) with
entries between -3 and 3, and the matrix drawn in the figure.
"""

from itertools import product

from mhb.figlib import FULL, figure

from _f6 import Diagram


def det(m, p=None):
    d = m[0][0] * m[1][1] - m[0][1] * m[1][0]
    return d if p is None else d % p


count = 0
for a, b, c, d in product(range(-3, 4), repeat=4):
    m = ((a, b), (c, d))
    if det(m) in (1, -1):                       # an element of GL_2(Z)
        reduced = tuple(tuple(x % 5 for x in row) for row in m)
        assert det(reduced, 5) == det(m) % 5
        count += 1
assert count > 100
M = ((2, 3), (1, 2))
assert det(M) == 1 and det(((2, 3), (1, 2)), 5) == 1

ALT = ("A commutative square: GL 2 of Z to the units of Z by det on top, GL 2 of Z mod 5 to the units of Z mod 5 "
       "by det below, and the maps induced by f going down the sides. Beside it, the matrix with rows 2, 3 and 1, 2, "
       "whose determinant is 1 in both rings.")


@figure("f6-fnt-determinant", size=(FULL, 1.4), alt=ALT)
def determinant(c):
    d = Diagram(c)
    d.obj("GZ", (0.0, 1.0), r"\mathrm{GL}_2(\mathbb{Z})")
    d.obj("UZ", (2.4, 1.0), r"\mathbb{Z}^{\times}")
    d.obj("G5", (0.0, 0.0), r"\mathrm{GL}_2(\mathbb{Z}/5)")
    d.obj("U5", (2.4, 0.0), r"(\mathbb{Z}/5)^{\times}")
    d.arr("GZ", "UZ", r"\det")
    d.arr("G5", "U5", r"\det", side="right")
    d.arr("GZ", "G5", r"\mathrm{GL}_2(f)", side="right", color="accent")
    d.arr("UZ", "U5", r"f^{\times}", side="left", color="accent")
    c.label((4.3, 0.5), r"\det \begin{pmatrix} 2 & 3 \\ 1 & 2 \end{pmatrix} = 1", size="footnotesize",
            box=(2.6, 0.8))
