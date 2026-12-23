"""G13, Chapter 7, fig:prj-proper. The 3-adic values of (2/3, 5/7, 6) before and after the division by the first entry."""

from fractions import Fraction

from mhb.figlib import FULL, figure, tint

P = 3
A = [Fraction(2, 3), Fraction(5, 7), Fraction(6)]


def order(x):
    n, a, b = 0, x.numerator, x.denominator
    while a % P == 0:
        n, a = n + 1, a // P
    while b % P == 0:
        n, b = n - 1, b // P
    return n


V = [order(x) for x in A]
LEAST = min(range(3), key=lambda i: V[i])
Q = [x / A[LEAST] for x in A]
W = [order(x) for x in Q]
assert V == [-1, 0, 1] and Q == [1, Fraction(15, 14), 9] and W == [v + 1 for v in V] == [0, 1, 2]
X0, DX, U = 7.4, 1.5, 0.95
name = lambda x: str(x.numerator) if x.denominator == 1 else f"{x.numerator}/{x.denominator}"

ALT = ("Two bar charts. Left, the values -1, 0 and 1 of the entries 2/3, 5/7 and 6, with one bar below the zero line. "
       "Right, the values 0, 1 and 2 of 1, 15/14 and 9, with no bar below the zero line. An arrow between them says: times 3/2.")


@figure("g13-prj-proper", size=(FULL, 2.6), alt=ALT)
def proper(c):
    for x0, values, entries in ((0, V, A), (X0, W, Q)):
        for y in (-1, 0, 1, 2):
            c.segment((x0 - 0.8, y * U), (x0 + 2 * DX + 0.8, y * U), color="ink" if y == 0 else "light", width=0.9 if y == 0 else 0.5)
            c.label((x0 - 0.8, y * U), str(y), pos="left", gap=5, size="footnotesize")
        for i, (v, e) in enumerate(zip(values, entries)):
            x = x0 + i * DX
            if v:
                c.path([(x - 0.3, 0), (x + 0.3, 0), (x + 0.3, v * U), (x - 0.3, v * U)], closed=True, fill=tint("accent", 0.7),
                       color="accent", width=0.8)
            else:
                c.segment((x - 0.3, 0), (x + 0.3, 0), color="accent", width=2.6)
            c.label((x, -U), name(e), pos="below", gap=8)
    c.arrow((2 * DX + 1.4, 0.9 * U), (X0 - 2.1, 0.9 * U), color="muted", width=0.9)
    c.label(((2 * DX + X0 - 0.7) / 2, 0.9 * U), f"\\cdot\\, {name(1 / A[LEAST])}", pos="above", gap=5)
