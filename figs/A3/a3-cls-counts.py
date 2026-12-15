"""A3, Chapter 12, fig:cls-counts. The number of groups of order n for n = 1, ..., 32.

Each bar is split into the abelian groups (lower part) and the nonabelian groups (upper part). The totals are the
first 32 terms of OEIS A000001. The abelian counts are computed here: by the structure theorem the number of abelian
groups of order p_1^a_1 ... p_r^a_r is the product of the partition numbers p(a_1) ... p(a_r). The program checks that
the abelian count never exceeds the total, that the total is 1 exactly when n is 1, a prime or 15, and that the peaks
are 14 at n = 16, 15 at n = 24 and 51 at n = 32.
"""

from mhb.figlib import FULL, figure, tint

TOTAL = [1, 1, 1, 2, 1, 2, 1, 5, 2, 2, 1, 5, 1, 2, 1, 14, 1, 5, 1, 5, 2, 2, 1, 15, 2, 2, 5, 4, 1, 4, 1, 51]
PART = [1, 1, 2, 3, 5, 7]


def abelian(n):
    c, p = 1, 2
    while n > 1:
        a = 0
        while n % p == 0:
            n, a = n // p, a + 1
        c, p = c * PART[a], p + 1
    return c


ABEL = [abelian(n) for n in range(1, 33)]
assert all(a <= t for a, t in zip(ABEL, TOTAL))
PRIMES = [n for n in range(2, 33) if all(n % d for d in range(2, n))]
assert [n for n in range(1, 33) if TOTAL[n - 1] == 1] == sorted([1, 15] + PRIMES)
assert (TOTAL[15], TOTAL[23], TOTAL[31]) == (14, 15, 51)
assert ABEL[31] == 7 and ABEL[15] == 5

ALT = ("A bar chart of the number of groups of order n for n from 1 to 32. Most bars have height 1 or 2. Taller bars "
       "stand at n = 8 and 12 (5 each), 16 (14), 18 and 20 (5 each), 24 (15), 27 (5), 28 and 30 (4 each) and 32 (51). "
       "The lower part of each bar, in a second colour, counts the abelian groups.")

SX, SY = 0.15, 0.052


@figure("a3-cls-counts", size=(FULL, 3.0), alt=ALT)
def counts(c):
    c.segment((0.3 * SX, 0), (33 * SX, 0), color="muted", width=0.45)
    c.segment((0.3 * SX, 0), (0.3 * SX, 53 * SY), color="muted", width=0.45)
    for v in (10, 20, 30, 40, 50):
        c.tick((0.3 * SX, v * SY), direction=(1, 0), color="muted")
        c.label((0.3 * SX, v * SY), str(v), pos="left", size="scriptsize", color="muted")
    for n, (t, a) in enumerate(zip(TOTAL, ABEL), start=1):
        x0, x1 = (n - 0.38) * SX, (n + 0.38) * SX
        c.region([(x0, 0), (x1, 0), (x1, a * SY), (x0, a * SY)], color="series1", k=0.45, edge="series1", width=0.3)
        if t > a:
            c.region([(x0, a * SY), (x1, a * SY), (x1, t * SY), (x0, t * SY)], color="series2", k=0.55,
                     edge="series2", width=0.3)
        if t >= 4:
            c.label((n * SX, t * SY), str(t), pos="above", size="scriptsize", gap=1.0)
        if n % 4 == 0 or n == 1:
            c.label((n * SX, 0), str(n), pos="below", size="scriptsize", color="muted")
    c.label((33 * SX, 0), "n", pos="right", size="footnotesize")
