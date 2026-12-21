"""A9, Chapter 1, fig:lalg-dim-two. The map z -> [x, z] in the two Lie algebras of dimension 2.

Both panels show the plane with basis x (horizontal) and y (vertical) and a few vectors z = ax + by as dots. In the
abelian algebra (left) every bracket is 0, so each dot goes to the origin. In the algebra with [x, y] = y (right)
the map sends ax + by to by, the projection onto the line of y along the line of x. The program computes each image
from the structure constants and checks it against the caption.
"""

from fractions import Fraction as Fr

from mhb.figlib import FULL, figure

# structure constants c[i][j] = coordinates of [x_i, x_j], basis x_0 = x, x_1 = y
ABELIAN = [[(0, 0), (0, 0)], [(0, 0), (0, 0)]]
SOLV = [[(0, 0), (0, 1)], [(0, -1), (0, 0)]]


def bracket(c, u, v):
    return tuple(sum(Fr(u[i]) * v[j] * c[i][j][k] for i in range(2) for j in range(2)) for k in range(2))


ZS = [(1, 1), (2, 0.5), (-1, 1.5), (1.5, -1), (-1.5, -0.5)]
X = (1, 0)
for a, b in ZS:
    assert bracket(ABELIAN, X, (Fr(a), Fr(b))) == (0, 0)
    assert bracket(SOLV, X, (Fr(a), Fr(b))) == (0, Fr(b))
    assert bracket(SOLV, (Fr(a), Fr(b)), (Fr(a), Fr(b))) == (0, 0)

ALT = ("Two copies of the plane with axes x and y and five dots. Left, the abelian algebra: an arrow runs from each "
       "dot to the origin. Right, the algebra with [x, y] = y: a horizontal arrow runs from each dot a x + b y to the "
       "point b y on the vertical axis.")


def frame(c):
    c.arrow((-2.3, 0), (2.4, 0), color="muted", width=0.5)
    c.arrow((0, -1.5), (0, 2.0), color="muted", width=0.5)
    c.label((2.4, 0), "x", pos="right", size="footnotesize")
    c.label((0, 2.0), "y", pos="above", size="footnotesize")


@figure("a9-lalg-dim-two", size=(FULL, 2.2), panels=2, alt=ALT)
def dim_two(left, right):
    frame(left)
    frame(right)
    for a, b in ZS:
        left.arrow((a, b), (0, 0), color="accent", width=0.8)
        left.point((a, b))
        img = bracket(SOLV, X, (Fr(a), Fr(b)))
        right.arrow((a, b), (float(img[0]), float(img[1])), color="accent", width=0.8)
        right.point((a, b))
        right.point((0, b), hollow=True, color="accent")
    left.label((0, -1.95), "[x, y] = 0", pos="center", size="footnotesize")
    right.label((0, -1.95), "[x, y] = y", pos="center", size="footnotesize")
