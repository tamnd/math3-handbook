"""D2, Chapter 3, fig:pst-eulerian-triangle. The Eulerian triangle for n <= 7 beside the Pascal triangle.

Right: row n holds A(n, 1), ..., A(n, n), the numbers of permutations of [n] with 0, ..., n - 1 descents. Left: row
n holds C(n - 1, 0), ..., C(n - 1, n - 1), with the same shape. Both rows are symmetric; the Pascal rows add up to
2^(n-1) and the Eulerian rows to n!. The coloured entries show the recurrence A(5, 3) = 3 A(4, 3) + 3 A(4, 2), that
is 66 = 3 * 11 + 3 * 11. The method: the program builds the Eulerian rows by the recurrence
A(n, k) = k A(n-1, k) + (n-k+1) A(n-1, k-1), checks them against the count of descents over all permutations for
n <= 7, and checks the row sums.
"""

from itertools import permutations
from math import comb, factorial

from mhb.figlib import FULL, figure, style

NMAX = 7
A = {(1, 1): 1}
for n in range(2, NMAX + 1):
    for k in range(1, n + 1):
        A[n, k] = k * A.get((n - 1, k), 0) + (n - k + 1) * A.get((n - 1, k - 1), 0)
for n in range(1, NMAX + 1):
    counts = [0] * n
    for w in permutations(range(n)):
        counts[sum(w[i] > w[i + 1] for i in range(n - 1))] += 1
    assert counts == [A[n, k] for k in range(1, n + 1)]
    assert sum(counts) == factorial(n)
assert A[5, 3] == 3 * A[4, 3] + 3 * A[4, 2] == 66
assert [A[7, k] for k in range(1, 8)] == [1, 120, 1191, 2416, 1191, 120, 1]

ALT = ("Two triangles of numbers with seven rows each. Left, the Pascal triangle from 1 to 1 6 15 20 15 6 1. Right, "
       "the Eulerian triangle from 1 to 1 120 1191 2416 1191 120 1. In the Eulerian triangle the 66 of row 5 and the "
       "two 11s above it are coloured, with arrows from the 11s to the 66.")


@figure("d2-pst-eulerian-triangle", size=(FULL, 2.3), alt=ALT)
def triangle(c):
    dy = 0.5
    for n in range(1, NMAX + 1):
        y = -(n - 1) * dy
        for k in range(1, n + 1):
            x = (k - (n + 1) / 2) * 0.42
            c.label((x, y), str(comb(n - 1, k - 1)), pos="center", size="scriptsize")
            x2 = 6.6 + (k - (n + 1) / 2) * 0.82
            col = "accent" if (n, k) in ((5, 3), (4, 2), (4, 3)) else "ink"
            c.label((x2, y), str(A[n, k]), pos="center", size="scriptsize", color=col)
        c.label((-2.0, y), f"n = {n}", pos="left", size="scriptsize", color="muted")
    for k in (2, 3):
        p = (6.6 + (k - 2.5) * 0.82, -3 * dy - 0.12)
        q = (6.6 + (3 - 3) * 0.82 + (k - 2.5) * 0.15, -4 * dy + 0.13)
        c.arrow(p, q, color="accent", width=style.CTRL)
    c.text((0.0, 0.5), "Pascal", pos="center", size="footnotesize", color="muted")
    c.text((6.6, 0.5), "Euler", pos="center", size="footnotesize", color="muted")
