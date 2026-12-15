"""T1, Chapter 2, fig:ord-orders-table. The orders of the units modulo n for n = 2, ..., 20.

Row n lists, for each a = 1, ..., n - 1, the order of a modulo n when gcd(a, n) = 1, and a small dot when a is not a
unit. A cell is blue when the order is phi(n), so that a is a primitive root. The rows 8, 12, 15, 16 and 20 have no
blue cell, since these n have no primitive root. The program computes the orders by search and checks this.
"""

from math import gcd

from mhb.figlib import FULL, figure, tint

NMAX = 20


def order(a, n):
    x, k = a % n, 1
    while x != 1:
        x, k = x * a % n, k + 1
    return k


def phi(n):
    return sum(1 for a in range(1, n + 1) if gcd(a, n) == 1)


ORD = {(n, a): order(a, n) for n in range(2, NMAX + 1) for a in range(1, n) if gcd(a, n) == 1}
NOROOT = [n for n in range(2, NMAX + 1) if all(ORD[(n, a)] < phi(n) for a in range(1, n) if gcd(a, n) == 1)]
assert NOROOT == [8, 12, 15, 16, 20]

ALT = ("A triangular table with rows n from 2 to 20 and columns a from 1 to 19. Each cell holds the order of a modulo "
       "n, or a dot when a is not a unit. Cells whose order equals phi of n are shaded blue. The rows 8, 12, 15, 16 "
       "and 20 have no shaded cell.")


@figure("t1-ord-orders-table", size=(FULL, 3.6), alt=ALT)
def table(c):
    w, h = 0.27, 0.16
    for a in range(1, NMAX):
        c.label((a * w, 0.1), str(a), pos="center", size="scriptsize", color="muted")
    c.text((NMAX * w / 2, 0.3), r"$a$", pos="center", size="footnotesize")
    for n in range(2, NMAX + 1):
        y = -(n - 1) * h
        c.label((0.05, y), str(n), pos="left", size="scriptsize", color="ink" if n not in NOROOT else "series2")
        for a in range(1, n):
            x = a * w
            if (n, a) not in ORD:
                c.point((x, y), color="light", r=0.8)
                continue
            if ORD[(n, a)] == phi(n):
                c.rounded_rect(x - w / 2 + 0.01, y - h / 2 + 0.01, x + w / 2 - 0.01, y + h / 2 - 0.01, 0.02,
                               color=tint("series1", 0.7), width=0.2, fill=tint("series1", 0.75))
            c.label((x, y), str(ORD[(n, a)]), pos="center", size="scriptsize")
    c.text((-0.25, -10 * h), r"$n$", pos="center", size="footnotesize")
