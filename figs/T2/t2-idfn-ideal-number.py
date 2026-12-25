"""T2, Chapter 3, fig:idfn-ideal-number. The ideal p2 = (2, 1 + sqrt(-5)) and the numbers x/sqrt(2) for x in p2.

p2 consists of the a + b s with a = b mod 2. The program checks that x^2/2 lies in Z[s] for each drawn x in p2, so that
x/sqrt(2) is an algebraic integer, that it does not for the other points, and that the cell of the lattice on the right
has the area sqrt(5), the area of the cell of Z[s].
"""

import math

from mhb.figlib import FULL, figure

S, R = math.sqrt(5), math.sqrt(2)
XM, YM = 4.3, 5.0


def half_square(a, b):
    """Is (a + b s)^2 / 2 = (a^2 - 5 b^2 + 2ab s)/2 in Z[s]?"""
    return (a * a - 5 * b * b) % 2 == 0


assert all(half_square(a, b) == ((a - b) % 2 == 0) for a in range(-9, 10) for b in range(-9, 10))
U, V = (R, 0.0), (1 / R, S / R)                          # sqrt(2) = 2/sqrt(2) and (1 + s)/sqrt(2)
assert abs(U[0] * V[1] - U[1] * V[0] - S) < 1e-12

ALT = ("Two panels at one scale. Left: the points of Z[sqrt(-5)] in a rectangular grid, with every second point of "
       "each row marked, in a chessboard pattern, and a rectangular cell from 0 to 1 and sqrt(-5). Right: the marked "
       "pattern made smaller by the factor sqrt(2), with a cell from 0 to sqrt(2) and (1 + sqrt(-5))/sqrt(2).")


@figure("t2-idfn-ideal-number", size=(FULL, 2.9), panels=2, alt=ALT)
def plot(left, right):
    left.region([(0, 0), (1, 0), (1, S), (0, S)], color="muted", k=0.75)
    right.region([(0, 0), U, (U[0] + V[0], V[1]), V], color="accent")
    for a in range(-9, 10):
        for b in range(-5, 6):
            x, y = a, b * S
            if abs(x) <= XM and abs(y) <= YM:
                if (a - b) % 2 == 0:
                    left.point((x, y), color="accent", r=1.9)
                else:
                    left.point((x, y), color="muted", r=0.9)
            if (a - b) % 2 == 0 and abs(x / R) <= XM and abs(y / R) <= YM:
                right.point((x / R, y / R), color="accent", r=1.9)
    left.label((0, 0), "0", pos="below", size="footnotesize")
    left.label((1, 0), "1", pos="below", size="footnotesize")
    left.label((0, S), r"\sqrt{-5}", pos="above", size="footnotesize")
    left.label((2, 0), "2", pos="below", size="footnotesize")
    left.label((1, S), r"1 + \sqrt{-5}", pos="above right", size="footnotesize")
    right.label((0, 0), "0", pos="below", size="footnotesize")
    right.label(U, r"\sqrt{2}", pos="below", size="footnotesize")
    right.label(V, r"(1 + \sqrt{-5})/\sqrt{2}", pos="above", size="footnotesize")
    left.caption = r"$\mathfrak{p}_2$ in $\mathbb{Z}[\sqrt{-5}]$"
    right.caption = r"$x/\sqrt{2}$ for $x \in \mathfrak{p}_2$"
