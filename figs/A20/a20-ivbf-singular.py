"""A20, Chapter 3, fig:ivbf-singular. The weights mu = Lambda_0 - a alpha_0 - b alpha_1 = Lambda_0 + m alpha_1 - a delta
(m = a - b) for A_1^(1), drawn at (m, -a) for 0 <= a <= 10 and 0 <= b <= 16. The program builds the normalized form
from eq:ivbf-cartan on the basis alpha_0^vee, alpha_1^vee, d (eps = (1, 1), (d | d) = 0), takes the Weyl vector rho with
<rho, alpha_i^vee> = 1 and <rho, d> = 0, and marks the weights with |mu + rho|^2 = |Lambda_0 + rho|^2. Checked: this
condition is m(m + 1) = 3a, and its solutions in the box are (m, a) = (0, 0), (-1, 0), (2, 2), (-3, 2), (3, 4),
(-4, 4), (5, 10), (-6, 10)."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import FULL, figure  # noqa: E402

from fractions import Fraction  # noqa: E402

A = ((2, -2), (-2, 2))
EPS = (Fraction(1), Fraction(1))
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


def sq(lam):
    return sum(lam[i] * GI[i][k] * lam[k] for i in range(3) for k in range(3))


LAMBDA0 = [Fraction(1), Fraction(0), Fraction(0)]
RHO = [Fraction(1), Fraction(1), Fraction(0)]


def weight(a, b):
    return [l0 - a * x - b * y for l0, x, y in zip(LAMBDA0, ALPHA[0], ALPHA[1])]


def shifted(lam):
    return sq([x + r for x, r in zip(lam, RHO)])


TARGET = shifted(LAMBDA0)
BOX = [(a, b) for a in range(11) for b in range(17)]
ON = sorted((a - b, a) for a, b in BOX if shifted(weight(a, b)) == TARGET)
OFF = [(a - b, -a) for a, b in BOX if shifted(weight(a, b)) != TARGET]
assert all((shifted(weight(a, b)) == TARGET) == ((a - b) * (a - b + 1) == 3 * a) for a, b in BOX)
assert ON == sorted([(0, 0), (-1, 0), (2, 2), (-3, 2), (3, 4), (-4, 4), (5, 10), (-6, 10)])

ALT = ("A grid of small grey dots at the points (m, -a) with a from 0 to 10 and m from a - 16 to a, so the grid is a "
       "slanted band below the horizontal axis. A curve, the parabola 3a = m(m + 1), opens downward from the points "
       "(0, 0) and (-1, 0). Eight larger filled dots lie on it: (0, 0), (-1, 0), (2, -2), (-3, -2), (3, -4), (-4, -4), "
       "(5, -10) and (-6, -10).")


@figure("a20-ivbf-singular", size=(FULL, 2.6), panels=1, aspect="auto", alt=ALT)
def draw(c):
    c.view(-16.8, 11.2, -12.0, 1.4)
    c.segment((-16.5, 0), (10.8, 0), color="muted", width=0.5)
    c.segment((0, -10.9), (0, 1.0), color="muted", width=0.5)
    c.label((10.8, 0), "m", pos="right", size="footnotesize")
    c.label((0, 1.0), "-a", pos="above", size="footnotesize")
    c.scatter(OFF, color="muted", r=1.0)
    xs = [-6.6 + 12.2 * k / 160 for k in range(161)]
    c.curve([(x, -x * (x + 1) / 3) for x in xs], color="accent", width=0.9)
    for m, a in ON:
        c.point((m, -a), r=2.3)
    c.label((0, 0), r"\Lambda_0", pos="above right", size="scriptsize")
    c.label((-6, -10), r"(-6, -10)", pos="left", size="scriptsize", halo=True)
    c.label((5.3, -11), r"(5, -10)", pos="right", size="scriptsize")
