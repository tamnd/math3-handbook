"""T1, Chapter 8, fig:pell-period-parity. Which d <= 100 have a solution of x^2 - d y^2 = -1.

By the theorem of the section, x^2 - d y^2 = -1 is solvable exactly when the period of sqrt(d) has odd length.
The program checks this against a direct search for small solutions, and checks that the 20 values of d are
2, 5, 10, 13, 17, 26, 29, 37, 41, 50, 53, 58, 61, 65, 73, 74, 82, 85, 89 and 97.
"""

import math

from mhb.figlib import FULL, figure


def period(d):
    a0 = math.isqrt(d)
    m, q, a, n = 0, 1, a0, 0
    while a != 2 * a0:
        m = q * a - m
        q = (d - m * m) // q
        a = (a0 + m) // q
        n += 1
    return n


SQ = {n * n for n in range(1, 11)}
K = {d: period(d) for d in range(2, 101) if d not in SQ}
NEG = [d for d in K if K[d] % 2]
assert NEG == [2, 5, 10, 13, 17, 26, 29, 37, 41, 50, 53, 58, 61, 65, 73, 74, 82, 85, 89, 97]
# a direct search: y below 4000 finds the -1 solution for every d in NEG and for no other d
FOUND = [d for d in K if any(math.isqrt(d * y * y - 1) ** 2 == d * y * y - 1 for y in range(1, 4000))]
assert FOUND == NEG
# every prime p = 1 mod 4 is in the list
assert all(p in NEG for p in range(5, 101, 4) if all(p % q for q in range(2, p)))

ALT = ("A ten by ten grid of the numbers 1 to 100. Squares are grey. The 20 numbers d for which x^2 - d y^2 = -1 has "
       "a solution are orange: 2, 5, 10, 13, 17, 26, 29, 37, 41, 50, 53, 58, 61, 65, 73, 74, 82, 85, 89 and 97. The "
       "other numbers are white. A small figure in the corner of each cell gives the period length of sqrt d.")


@figure("t1-pell-period-parity", size=(FULL, 2.9), aspect="auto", alt=ALT)
def plot(c):
    c.view(-0.1, 10.1, -0.1, 10.1)
    for d in range(1, 101):
        i, j = (d - 1) % 10, 9 - (d - 1) // 10
        box = [(i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1)]
        if d in SQ:
            c.region(box, color="muted", k=0.75, edge="light")
        elif d in NEG:
            c.region(box, color="series2", k=0.55, edge="light")
        else:
            c.region(box, color="light", k=1.0, edge="light")
        c.label((i + 0.5, j + 0.5), str(d), pos="center", size="footnotesize", math=False)
        if d in K:
            c.label((i + 0.93, j + 0.07), str(K[d]), pos="above left", size="tiny", color="muted", gap=0)
