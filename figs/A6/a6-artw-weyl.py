"""A6, Chapter 11, fig:artw-weyl. The operators X and the derivative on k[x], on the basis 1, x, x^2, x^3, x^4.

X is multiplication by x. It sends x^m to x^(m+1) (arrows to the right, labelled X). The derivative sends x^m to m x^(m-1) (arrows to the left,
labelled m). The program applies both operators to the coefficient lists and checks that the derivative of x f minus x
times the derivative of f is f on each basis vector, and that m applications of the derivative send x^m to the nonzero
constant m!.
"""

from math import factorial

from mhb.figlib import FULL, figure

M = 5


def times_x(f):
    return [0] + f


def deriv(f):
    return [k * f[k] for k in range(1, len(f))] or [0]


def trim(f):
    while len(f) > 1 and f[-1] == 0:
        f = f[:-1]
    return f


for m in range(M + 3):
    e = [0] * m + [1]
    lhs = [p - q for p, q in zip(deriv(times_x(e)), times_x(deriv(e)) + [0] * 5)]
    assert trim(lhs) == trim(e)
    f = e
    for _ in range(m):
        f = deriv(f)
    assert trim(f) == [factorial(m)]
LABELS = [m for m in range(1, M)]
assert [trim(deriv([0] * m + [1]))[-1] for m in range(1, M)] == LABELS

ALT = ("Five monomials in a row, labelled 1, x, x squared, x cubed and x to the 4. Arrows above the row go from each "
       "monomial to the next, carry the letter X and stand for multiplication by x. Arrows below the row go from each monomial back to the one before "
       "and stand for the derivative; they carry the numbers 1, 2, 3 and 4.")


@figure("a6-artw-weyl", size=(FULL, 1.5), alt=ALT)
def weyl(c):
    s = 1.6
    for m in range(M):
        c.label((m * s, 0), "1" if m == 0 else ("x" if m == 1 else rf"x^{m}"), pos="center", size="footnotesize")
    for m in range(M - 1):
        c.arrow((m * s + 0.2, 0.18), ((m + 1) * s - 0.2, 0.18), color="series1", label="X", pos="above", at=0.5)
        c.arrow(((m + 1) * s - 0.2, -0.18), (m * s + 0.2, -0.18), color="series2", label=str(LABELS[m]),
                pos="below", at=0.5)
    c.label(((M - 1) * s + 0.5, 0.25), "X", pos="right", color="series1", size="footnotesize")
    c.label(((M - 1) * s + 0.5, -0.25), r"\partial", pos="right", color="series2", size="footnotesize")
