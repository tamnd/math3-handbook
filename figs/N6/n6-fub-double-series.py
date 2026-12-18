"""N6, Chapter 7, fig:fub-double-series. A double series whose sums by rows and by columns differ.

The array a_mn, m, n >= 1, has 1 on the diagonal, -1 just below it (m = n + 1) and 0 elsewhere. The figure shows the
corner with m, n <= 5. The sum of row m is 1 for m = 1 and 0 for m >= 2, so the sum of the row sums is 1. The sum of
each column is 1 - 1 = 0, so the sum of the column sums is 0. The Go package examples/N6/fubini checks both with
exact rationals.

The program checks the row and column sums of the full rows and columns (cut at 7, past the support).
"""

from mhb.figlib import FULL, figure


def a(m, n):
    return 1 if m == n else (-1 if m == n + 1 else 0)


K = 5
ROWS = [sum(a(m, n) for n in range(1, K + 3)) for m in range(1, K + 1)]
COLS = [sum(a(m, n) for m in range(1, K + 3)) for n in range(1, K + 1)]
assert ROWS == [1, 0, 0, 0, 0] and COLS == [0, 0, 0, 0, 0]

ALT = ("A five by five table of numbers with dots to the right and below. The diagonal holds 1, the places just "
       "below the diagonal hold -1, and the rest are 0, drawn light. A column on the right gives the row sums 1, 0, "
       "0, 0, 0, which add up to 1. A row at the bottom gives the column sums 0, 0, 0, 0, 0, which add up to 0.")


@figure("n6-fub-double-series", size=(3.6, 2.4), alt=ALT)
def double_series(c):
    for m in range(1, K + 1):
        for n in range(1, K + 1):
            v = a(m, n)
            text = {1: "1", -1: "-1", 0: "0"}[v]
            c.label((n, -m), text, pos="center", size="small", color="ink" if v else "muted")
        c.label((K + 0.8, -m), r"\cdots", pos="center", size="small", color="muted")
        c.label((K + 2.0, -m), str(ROWS[m - 1]), pos="center", size="small", color="accent")
    for n in range(1, K + 1):
        c.label((n, -K - 0.8), r"\vdots", pos="center", size="small", color="muted")
        c.label((n, -K - 2.0), str(COLS[n - 1]), pos="center", size="small", color="accent")
    c.segment((K + 1.5, -0.4), (K + 1.5, -K - 0.6), color="muted", width=0.5)
    c.segment((0.4, -K - 1.5), (K + 0.6, -K - 1.5), color="muted", width=0.5)
    c.label((K + 2.0, 0.1), r"\textstyle\sum_n", pos="center", size="footnotesize")
    c.label((-0.3, -K - 2.0), r"\textstyle\sum_m", pos="center", size="footnotesize")
    c.label((K + 2.0, -K - 2.0), r"1 \ne 0", pos="center", size="small", color="accent")
    for n in range(1, K + 1):
        c.label((n, 0.1), str(n), pos="center", size="footnotesize", color="muted")
        c.label((-0.3, -n), str(n), pos="center", size="footnotesize", color="muted")
