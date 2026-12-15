"""T1, Chapter 2, fig:ord-decimal-periods. The period of the decimal of 1/p for the primes p < 200.

A point over each prime p other than 2 and 5 has the height ord_p(10), the length of the period of 1/p. Every point
lies on or below the line p - 1, at a height that divides p - 1. The orange points on the line are the full-period
primes 7, 17, 19, 23, 29, 47, 59, 61, 97, 109, 113, 131, 149, 167, 179, 181 and 193. The program computes the orders
and checks these facts.
"""

from mhb.figlib import FULL, figure

PMAX = 200
PRIMES = [p for p in range(3, PMAX) if p != 5 and all(p % q for q in range(2, int(p ** 0.5) + 1))]


def order(a, n):
    x, k = a % n, 1
    while x != 1:
        x, k = x * a % n, k + 1
    return k


ORD = {p: order(10, p) for p in PRIMES}
FULLP = [p for p in PRIMES if ORD[p] == p - 1]
assert FULLP == [7, 17, 19, 23, 29, 47, 59, 61, 97, 109, 113, 131, 149, 167, 179, 181, 193]
assert all((p - 1) % ORD[p] == 0 for p in PRIMES)

ALT = ("A scatter plot over the primes p below 200 other than 2 and 5, with the length of the period of 1/p as the "
       "height and a line of slope 1 for p - 1. Seventeen orange points lie on the line, the full-period primes "
       "from 7 to 193. The blue points lie below it, at heights that divide p - 1.")


@figure("t1-ord-decimal-periods", size=(FULL, 2.4), alt=ALT)
def plot(c):
    sx, sy = 6.0 / PMAX, 2.0 / PMAX
    c.segment((0, 0), (PMAX * sx, (PMAX - 1) * sy), color="light", width=0.6)
    for v in (0, 50, 100, 150, 200):
        c.label((-0.05, v * sy), str(v), pos="left", size="scriptsize")
        c.label((v * sx, 0), str(v), pos="below", size="scriptsize")
    for p, k in ORD.items():
        c.point((p * sx, k * sy), color="series2" if p in FULLP else "series1", r=1.3)
    c.segment((0, 0), (PMAX * sx, 0), color="ink", width=0.5)
    c.segment((0, 0), (0, PMAX * sy), color="ink", width=0.5)
    c.text((PMAX * sx / 2, -0.35), r"$p$", pos="center", size="footnotesize")
    c.label((185 * sx, 160 * sy), r"p - 1", pos="right", size="scriptsize", color="muted")
