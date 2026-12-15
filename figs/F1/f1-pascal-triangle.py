"""F1, Chapter 7, fig:pascal-triangle. Pascal's triangle, rows 0 to 7, with the rule C(5, 2) = C(4, 1) + C(4, 2).

Each number is the sum of the two numbers above it. The method: the program builds the rows by Pascal's rule, checks
each entry against n! / (k! (n - k)!), and marks the entries 4 and 6 of row 4 and their sum 10 in row 5.
"""

from math import comb, factorial

from mhb.figlib import figure

ROWS = 8
T = [[1]]
for n in range(1, ROWS):
    T.append([1] + [T[n - 1][k - 1] + T[n - 1][k] for k in range(1, n)] + [1])
assert all(T[n][k] == factorial(n) // (factorial(k) * factorial(n - k)) == comb(n, k)
           for n in range(ROWS) for k in range(n + 1))
assert T[4][1] + T[4][2] == T[5][2] == 10

ALT = ("Pascal's triangle with eight rows, from 1 at the top to 1 7 21 35 35 21 7 1 at the bottom. In row 4, which "
       "reads 1 4 6 4 1, the numbers 4 and 6 are marked, and two arrows lead from them to the number 10 below them "
       "in row 5.")


@figure("f1-pascal-triangle", size=(3.4, 2.3), alt=ALT)
def pascal(c):
    dx, dy = 0.5, 0.42

    def at(n, k):
        return ((k - n / 2) * dx, -n * dy)

    mark = {(4, 1), (4, 2), (5, 2)}
    for n in range(ROWS):
        c.text((-ROWS / 2 * dx - 0.35, -n * dy), f"row {n}", pos="left", size="scriptsize", color="muted")
        for k in range(n + 1):
            c.label(at(n, k), str(T[n][k]), pos="center", size="small",
                    color="accent" if (n, k) in mark else "ink")
    for k in (1, 2):
        p, q = at(4, k), at(5, 2)
        c.arrow((p[0] + (q[0] - p[0]) * 0.28, p[1] + (q[1] - p[1]) * 0.28),
                (p[0] + (q[0] - p[0]) * 0.72, p[1] + (q[1] - p[1]) * 0.72), color="accent", width=0.6)
