"""A7, Chapter 9, fig:hsam-graded. The monomials of k[x, y] on a grid, with the pieces of degree n as diagonals.

The dot at (a, b) is x^a y^b. The program checks that the diagonal a + b = n has n + 1 dots.
"""

from mhb.figlib import WIDE, figure, tint

N = 4
DIAG = [[(a, n - a) for a in range(n + 1)] for n in range(N + 1)]
assert all(len(d) == n + 1 for n, d in enumerate(DIAG))

ALT = ("A triangular grid of dots with the exponent of x across and the exponent of y up. Five parallel diagonals "
       "join the dots of degree 0, 1, 2, 3 and 4, with 1, 2, 3, 4 and 5 dots. The dots of degree 2 are labelled "
       "x^2, xy and y^2.")
COL = "accent"
S = 0.62


@figure("a7-hsam-graded", size=(WIDE * 0.55, 2.4), alt=ALT)
def graded(c):
    c.arrow((0, 0), ((N + 0.9) * S, 0), color="muted", width=0.5)
    c.arrow((0, 0), (0, (N + 0.9) * S), color="muted", width=0.5)
    c.label(((N + 0.9) * S, 0), "a", pos="right", size="footnotesize")
    c.label((0, (N + 0.9) * S), "b", pos="above", size="footnotesize")
    for n, d in enumerate(DIAG):
        if n:
            c.segment((n * S, 0), (0, n * S), color=COL if n == 2 else tint(COL, 0.5), width=1.0 if n == 2 else 0.7)
        for a, b in d:
            c.point((a * S, b * S), color=COL if n == 2 else "ink")
        c.label((n * S, 0), "S_%d" % n, pos="below", size="footnotesize", gap=5)
    for (a, b), name in (((2, 0), "x^2"), ((1, 1), "xy"), ((0, 2), "y^2")):
        c.label((a * S, b * S), name, pos="above right" if (a, b) != (0, 2) else "right", size="footnotesize", gap=5)
