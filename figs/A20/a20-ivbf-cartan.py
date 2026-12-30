"""A20, Chapter 3, fig:ivbf-cartan. The form of prop:ivbf-cartan on the real plane spanned by K and d, for
A = (2, -2; -2, 2) with eps = (1, 1) and the realization of ex:kmal-realization-affine. The program builds the Gram
matrix on the basis alpha_1^vee, alpha_2^vee, d from eq:ivbf-cartan ((alpha_i^vee | h) = eps_i <alpha_i, h>,
(d | d) = 0), changes to the basis alpha_1^vee, K, d, and checks that it is [[2, 0, 0], [0, 0, 1], [0, 1, 0]] with
determinant -2. So the value at sK + td is 2st, and the curves are the level sets 2st = +-1, +-2."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import FULL, figure  # noqa: E402

from fractions import Fraction  # noqa: E402

A = ((2, -2), (-2, 2))
EPS = (Fraction(1), Fraction(1))
# <alpha_i, h> on the basis alpha_1^vee, alpha_2^vee, d: a_ji on alpha_j^vee, and <alpha_1, d> = 0, <alpha_2, d> = 1.
ALPHA = [[Fraction(A[j][i]) for j in range(2)] + [Fraction(i)] for i in range(2)]
G = [[Fraction(0)] * 3 for _ in range(3)]
for i in range(2):
    for k in range(3):
        G[i][k] = EPS[i] * ALPHA[i][k]
        G[k][i] = G[i][k]
assert G[2][2] == 0 and all(G[i][k] == G[k][i] for i in range(3) for k in range(3))
NEW = [(1, 0, 0), (1, 1, 0), (0, 0, 1)]            # alpha_1^vee, K = alpha_1^vee + alpha_2^vee, d


def form(u, v):
    return sum(u[i] * G[i][k] * v[k] for i in range(3) for k in range(3))


GRAM = [[form(u, v) for v in NEW] for u in NEW]
assert GRAM == [[2, 0, 0], [0, 0, 1], [0, 1, 0]]
DET = (GRAM[0][0] * (GRAM[1][1] * GRAM[2][2] - GRAM[1][2] * GRAM[2][1])
       - GRAM[0][1] * (GRAM[1][0] * GRAM[2][2] - GRAM[1][2] * GRAM[2][0])
       + GRAM[0][2] * (GRAM[1][0] * GRAM[2][1] - GRAM[1][1] * GRAM[2][0]))
assert DET == -2
assert form((3, 3, 0), (0, 0, 5)) == 15 and form((1, 1, 2), (1, 1, 2)) == 2 * 1 * 2

R = 2.4
LEVELS = (1, 2, -1, -2)

ALT = ("A plane with a horizontal axis labelled K and a vertical axis labelled d, both drawn as the null lines of the "
       "form. Four pairs of hyperbola branches show the levels 2st = 1, 2 in the first and third quadrants and "
       "2st = -1, -2 in the second and fourth quadrants. The level 1 and level -1 curves are labelled.")


def branch(level, sign):
    """Points of 2st = level with s of the given sign, inside the square of half side R."""
    out = []
    smin = abs(level) / (2 * R)
    for k in range(121):
        s = smin + (R - smin) * k / 120
        out.append((sign * s, level / (2 * sign * s)))
    return out


@figure("a20-ivbf-cartan", size=(FULL * 0.6, 2.6), panels=1, aspect="equal", alt=ALT)
def draw(c):
    c.view(-R - 1.4, R + 1.4, -R - 0.3, R + 0.5)
    c.segment((-R, 0), (R, 0), color="ink", width=0.9)
    c.segment((0, -R), (0, R), color="ink", width=0.9)
    c.label((R, 0), "K", pos="right", size="footnotesize")
    c.label((0, R), "d", pos="above", size="footnotesize")
    for lev in LEVELS:
        for sign in (1, -1):
            c.curve(branch(lev, sign), color="accent" if lev > 0 else "muted", width=0.8)
    c.label((R, 1 / (2 * R)), "2st = 1", pos="above right", size="scriptsize")
    c.label((-R, 1 / (2 * R)), "2st = -1", pos="left", size="scriptsize")
