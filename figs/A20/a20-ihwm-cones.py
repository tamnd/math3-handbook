"""A20, Chapter 6, fig:ihwm-cones. The cones D(lambda_1) and D(lambda_2) for a matrix of size 2, in the coordinates
of Q: the point x alpha_1 + y alpha_2 is drawn at (x, y). Here lambda_1 = 0 and lambda_2 = (5/2) alpha_1 - (3/2) alpha_2,
so lambda_2 - lambda_1 is not in Q and the two lattices of dots do not meet. For mu = lambda_1 - 3 alpha_1 - 2 alpha_2
the dots nu >= mu are shaded. Checked: they are the 12 points lambda_1 - a alpha_1 - b alpha_2 with a <= 3, b <= 2, and
no point of D(lambda_2) is >= mu."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import FULL, figure  # noqa: E402

from fractions import Fraction  # noqa: E402

A = ((2, -2), (-2, 2))          # A_1^(1), indices 0 and 1


L1 = (Fraction(0), Fraction(0))
L2 = (Fraction(5, 2), Fraction(-3, 2))
X0, X1, Y0, Y1 = -5.6, 3.4, -5.6, 1.2
D1 = [(L1[0] - a, L1[1] - b) for a in range(9) for b in range(9) if L1[0] - a >= X0 and L1[1] - b >= Y0]
D2 = [(L2[0] - a, L2[1] - b) for a in range(9) for b in range(9) if L2[0] - a >= X0 and L2[1] - b >= Y0]
MU = (Fraction(-3), Fraction(-2))


def geq(p, q):
    """p >= q: p - q is in Q_+."""
    d = (p[0] - q[0], p[1] - q[1])
    return all(x.denominator == 1 and x >= 0 for x in d)


UP = [p for p in D1 + D2 if geq(p, MU)]
assert not set(D1) & set(D2)
assert len(UP) == 12 and all(p in D1 for p in UP)

ALT = ("Two quarter planes that open down and to the left, with corners lambda_1 at the origin and lambda_2 at "
       "(2.5, -1.5). Filled dots fill the first, at the integer points; hollow dots fill the second, at points with "
       "half-integer coordinates. A shaded rectangle from mu = (-3, -2) to lambda_1 holds 12 dots: the weights at or "
       "above mu.")


@figure("a20-ihwm-cones", size=(3.9, 2.9), panels=1, aspect="equal", alt=ALT)
def draw(c):
    c.view(X0 - 0.3, X1 + 0.3, Y0 - 0.3, Y1 + 0.3)
    c.region([(-3.25, -2.25), (0.25, -2.25), (0.25, 0.25), (-3.25, 0.25)], color="accent")
    for L in (L1, L2):
        c.segment((float(L[0]), float(L[1])), (X0, float(L[1])), color="muted", width=0.5)
        c.segment((float(L[0]), float(L[1])), (float(L[0]), Y0), color="muted", width=0.5)
    for p in D1:
        c.point((float(p[0]), float(p[1])), r=1.3, color="accent" if p in UP else "ink")
    for p in D2:
        c.point((float(p[0]), float(p[1])), r=1.3, hollow=True)
    c.label((0, 0), r"\lambda_1", pos="above right", size="scriptsize", halo=True)
    c.label((2.5, -1.5), r"\lambda_2", pos="above right", size="scriptsize", halo=True)
    c.label((-3, -2), r"\mu", pos="below left", size="scriptsize", halo=True)
    c.arrow((1.3, 0.6), (2.3, 0.6), width=0.5, label=r"\alpha_1", pos="above")
    c.arrow((1.3, 0.6), (1.3, 1.6), width=0.5)
    c.label((1.3, 1.6), r"\alpha_2", pos="left", size="scriptsize")
