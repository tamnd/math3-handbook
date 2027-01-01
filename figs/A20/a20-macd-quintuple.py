"""A20, Chapter 8, fig:macd-quintuple. The positive roots m alpha_0 + n delta of A_2^(2) (Kac numbering, A = (2, -4;
-1, 2)) with n <= 7, at the points (m, n), one column for each family of factors in the quintuple product. Checked:
the real roots are computed as the images of the simple roots under the reflections r_0(x, y) = (4y - x, y) and
r_1(x, y) = (x, x - y) in the coordinates x alpha_0 + y alpha_1, and they are exactly the roots +-alpha_0 + n delta
and +-2 alpha_0 + n delta (n odd) of the text; the square length of m alpha_0 + n delta is m^2; delta = 2 alpha_0 +
alpha_1 is orthogonal to both simple roots."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import FULL, figure  # noqa: E402

NMAX = 7
GRAM = ((1, -2), (-2, 4))              # (alpha_i | alpha_j), symmetrizing A = (2, -4; -1, 2)
A = ((2, -4), (-1, 2))
for i in range(2):
    for j in range(2):
        assert A[i][j] * GRAM[i][i] == 2 * GRAM[i][j]


def form(p, r):
    return sum(p[i] * GRAM[i][j] * r[j] for i in range(2) for j in range(2))


assert form((2, 1), (1, 0)) == 0 and form((2, 1), (0, 1)) == 0


def r0(p):
    return (4 * p[1] - p[0], p[1])


def r1(p):
    return (p[0], p[0] - p[1])


# the orbit of the simple roots, inside a box much larger than the part drawn
seen = {(1, 0), (0, 1)}
todo = list(seen)
while todo:
    p = todo.pop()
    for r in (r0(p), r1(p)):
        if r not in seen and max(abs(r[0]), abs(r[1])) <= 80:
            seen.add(r)
            todo.append(r)
real = set()
for (x, y) in seen:
    m, n = x - 2 * y, y
    if (x >= 0 and y >= 0) and n <= NMAX:
        real.add((m, n))
        assert form((x, y), (x, y)) == m * m
claimed = ({(1, n) for n in range(0, NMAX + 1)} | {(-1, n) for n in range(1, NMAX + 1)}
           | {(2, n) for n in range(1, NMAX + 1, 2)} | {(-2, n) for n in range(1, NMAX + 1, 2)})
assert real == claimed, sorted(real ^ claimed)
IMAG = [(0, n) for n in range(1, NMAX + 1)]
SIMPLE = [(1, 0), (-2, 1)]              # alpha_0 and alpha_1 = delta - 2 alpha_0

FACTORS = {-2: r"1 - z^{-2}q^{2n-1}", -1: r"1 - z^{-1}q^{n}", 0: r"1 - q^{n}", 1: r"1 - zq^{n-1}",
           2: r"1 - z^{2}q^{2n-1}"}

ALT = ("Five columns of points, at m = -2, -1, 0, 1, 2 from left to right, with the rows n = 0 to 7 numbered on the "
       "left. The column m = 1 has points in every row from 0 to 7, the columns m = -1 and m = 0 in every row from 1 "
       "to 7, and the columns m = -2 and m = 2 only in the odd rows 1, 3, 5, 7. The middle column is drawn hollow. "
       "The points alpha_0 at (1, 0) and alpha_1 at (-2, 1) are larger and labelled. Under each column is its "
       "factor: 1 - z^-2 q^(2n-1), 1 - z^-1 q^n, 1 - q^n, 1 - z q^(n-1) and 1 - z^2 q^(2n-1).")


@figure("a20-macd-quintuple", size=(FULL, 3.0), panels=1, aspect="auto", alt=ALT)
def draw(c):
    c.view(-3.3, 3.0, -1.4, NMAX + 0.9)
    for n in range(NMAX + 1):
        c.label((-2.95, n), str(n), pos="left", size="scriptsize")
    c.label((-2.95, NMAX + 0.55), r"n", pos="left", size="scriptsize")
    for p in sorted(real):
        c.point(p, r=3.2 if p in SIMPLE else 1.8)
    for p in IMAG:
        c.point(p, r=1.8, hollow=True)
    c.label((1, 0), r"\alpha_0", pos="right", size="scriptsize", halo=True)
    c.label((-2, 1), r"\alpha_1", pos="right", size="scriptsize", halo=True)
    for m, text in FACTORS.items():
        c.label((m, -0.75), text, pos="below", size="scriptsize")
