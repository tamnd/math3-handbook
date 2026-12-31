"""A20, Chapter 3, fig:ivbf-light-cone. The normalized form of A_1^(1) (indices 0, 1, marks and comarks 1, 1) on
h^* = span(alpha_1, delta, Lambda_0). The program builds the Gram matrix of h on the basis alpha_0^vee, alpha_1^vee, d
from eq:ivbf-cartan with eps_i = a_i / a_i^vee = 1 and (d | d) = 0, inverts it, and evaluates the dual form on the
elements of h^* given by their values on that basis. Checked: on alpha_1, delta, Lambda_0 the Gram matrix is
[[2, 0, 0], [0, 0, 1], [0, 1, 0]] (eq:ivbf-light-cone), the roots +-alpha_1 + n delta have length 2, n delta has length
0, and Lambda_0 + n alpha_1 - n^2 delta has length 0 for |n| <= 2."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import FULL, figure  # noqa: E402

from fractions import Fraction  # noqa: E402

A = ((2, -2), (-2, 2))
MARKS, COMARKS = (1, 1), (1, 1)
EPS = [Fraction(MARKS[i], COMARKS[i]) for i in range(2)]
ALPHA = [[Fraction(A[j][i]) for j in range(2)] + [Fraction(int(i == 0))] for i in range(2)]   # <alpha_i, basis>
G = [[Fraction(0)] * 3 for _ in range(3)]
for i in range(2):
    for k in range(3):
        G[i][k] = G[k][i] = EPS[i] * ALPHA[i][k]


def inverse(m):
    n = len(m)
    a = [row[:] + [Fraction(int(i == j)) for j in range(n)] for i, row in enumerate(m)]
    for col in range(n):
        piv = next(r for r in range(col, n) if a[r][col] != 0)
        a[col], a[piv] = a[piv], a[col]
        p = a[col][col]
        a[col] = [x / p for x in a[col]]
        for r in range(n):
            if r != col and a[r][col] != 0:
                f = a[r][col]
                a[r] = [x - f * y for x, y in zip(a[r], a[col])]
    return [row[n:] for row in a]


GI = inverse(G)


def dual(lam, mu):
    """(lam | mu) = <lam, nu^{-1} mu> for elements of h^* given by their values on the basis."""
    return sum(lam[i] * GI[i][k] * mu[k] for i in range(3) for k in range(3))


ALPHA1 = ALPHA[1]
DELTA = [MARKS[0] * x + MARKS[1] * y for x, y in zip(ALPHA[0], ALPHA[1])]
LAMBDA0 = [Fraction(1), Fraction(0), Fraction(0)]
BASIS = (ALPHA1, DELTA, LAMBDA0)
assert [[dual(u, v) for v in BASIS] for u in BASIS] == [[2, 0, 0], [0, 0, 1], [0, 1, 0]]


def vec(x, y, z):
    return [x * a + y * b + z * c for a, b, c in zip(ALPHA1, DELTA, LAMBDA0)]


def norm(x, y, z):
    return dual(vec(x, y, z), vec(x, y, z))


assert all(norm(s, n, 0) == 2 for s in (1, -1) for n in range(-3, 4)) and all(norm(0, n, 0) == 0 for n in range(4))
CONE = [(n, -n * n) for n in range(-2, 3)]
assert all(norm(x, y, 1) == 0 for x, y in CONE) and norm(0, -1, 1) < 0 and norm(0, 1, 1) > 0

ALT = ("Two panels with a horizontal axis x, the coefficient of alpha_1, and a vertical axis y, the coefficient of "
       "delta. Panel (a), level 0: two vertical lines x = 1 and x = -1 carry filled dots, the roots plus or minus "
       "alpha_1 plus n delta, and the vertical axis carries hollow dots at the multiples of delta, the null vectors. "
       "Panel (b), level 1: a downward parabola y = -x^2 through the origin, with the region below it shaded, where "
       "the form is negative, and five filled dots on the parabola at x = -2, -1, 0, 1, 2; the dot at the origin is "
       "Lambda_0.")


@figure("a20-ivbf-light-cone", size=(FULL, 2.8), panels=2, aspect="equal", alt=ALT)
def draw(a, b):
    for c in (a, b):
        c.view(-2.9, 2.9, -4.6, 1.6)
        c.segment((-2.7, 0), (2.7, 0), color="muted", width=0.5)
        c.segment((0, -4.4), (0, 1.4), color="muted", width=0.5)
        c.label((2.7, 0), "x", pos="right", size="footnotesize")
        c.label((0, 1.4), "y", pos="above", size="footnotesize")
    for s in (1, -1):
        a.segment((s, -4.4), (s, 1.4), color="accent", width=0.8)
        for n in range(-4, 2):
            assert norm(s, n, 0) == 2
            a.point((s, n), r=2.2)
    for n in range(-4, 2):
        a.point((0, n), r=2.0, hollow=True)
    a.label((1, 1.4), r"|\lambda|^2 = 2", pos="above right", size="scriptsize")
    xs = [-2.1 + 4.2 * k / 120 for k in range(121)]
    curve = [(x, -x * x) for x in xs]
    b.region(curve, color="accent", k=0.85)
    b.curve(curve, color="accent", width=0.9)
    for x, y in CONE:
        b.point((x, y), r=2.2)
    b.label((0, 0), r"\Lambda_0", pos="above right", size="scriptsize")
    b.label((1, -1), r"\Lambda_0 + \alpha_1 - \delta", pos="right", size="scriptsize")
