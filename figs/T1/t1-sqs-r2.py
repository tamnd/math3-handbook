"""T1, Chapter 6, fig:sqs-r2. The number r_2(n) of representations n = x^2 + y^2 for n <= 100.

r_2(n) counts the pairs of integers (x, y), signs and order included. It is 0 for 57 of the n <= 100, and its
largest value is 16, at n = 65 and n = 85. The program counts the pairs directly and checks them against the formula
r_2(n) = 4 (d_1(n) - d_3(n)).
"""

import math

from mhb.figlib import FULL, figure

N = 100


def r2(n):
    m = math.isqrt(n)
    return sum(1 for x in range(-m, m + 1) for y in range(-m, m + 1) if x * x + y * y == n)


R = {n: r2(n) for n in range(1, N + 1)}
assert all(R[n] == 4 * sum((1 if d % 4 == 1 else -1) for d in range(1, n + 1, 2) if n % d == 0) for n in R)
assert sum(1 for n in R if R[n] == 0) == 57 and max(R.values()) == 16
assert [n for n in R if R[n] == 16] == [65, 85]

ALT = ("Bars of r2(n), the number of integer pairs (x, y) with x squared plus y squared equal to n, for n from 1 to "
       "100. Most bars are 0, 4 or 8, and 57 of the n have no bar at all. The tallest bars, of height 16, are at "
       "65 and 85. The bars at the squares 25 and 100 have height 12.")


@figure("t1-sqs-r2", size=(FULL, 1.8), alt=ALT, aspect="auto")
def bars(c):
    c.axes(0, N + 2, 0, 17.5, xlabel="n", ylabel=r"r_2(n)", xticks=[1, 20, 40, 60, 80, 100],
           yticks=[4, 8, 12, 16], over=1.5)
    for n, v in R.items():
        if v:
            c.segment((n, 0), (n, v), color="series2" if v == 16 else "series1", width=1.6)
    for n in (65, 85):
        c.label((n, 16), str(n), pos="above", size="scriptsize", color="series2", math=False)
