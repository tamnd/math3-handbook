"""T1, Chapter 1, fig:zn-root-counts. The number of solutions of x^2 = 1 (mod n) for n = 1, ..., 100.

A bar over each n has the height N(n), the number of x in 0, ..., n - 1 with x^2 = 1 (mod n). The bars of the odd
primes and their powers have the height 2. The values 1, 2, 4 and 8 occur; they are products of the counts for the
prime powers of n, by the Chinese remainder theorem: 2 for each odd prime, and 1, 2 or 4 for the power of 2 (for
2, 4, and 8 or more). The program counts by search and checks this product formula.
"""

from mhb.figlib import FULL, figure, tint

NMAX = 100


def count(n):
    return sum(1 for x in range(n) if (x * x - 1) % n == 0)


def formula(n):
    e = 0
    while n % 2 == 0:
        n //= 2
        e += 1
    r = {0: 1, 1: 1, 2: 2}.get(e, 4)
    p = 3
    while n > 1:
        if n % p == 0:
            r *= 2
            while n % p == 0:
                n //= p
        p += 2
    return r


CNT = {n: count(n) for n in range(1, NMAX + 1)}
assert all(CNT[n] == formula(n) for n in CNT)
assert sorted(set(CNT.values())) == [1, 2, 4, 8]

ALT = ("A bar chart over n from 1 to 100. The bars have the heights 1, 2, 4 or 8, the number of solutions of x "
       "squared congruent to 1 modulo n. Most bars have height 2 or 4; the bars of height 8 are at 24, 40, 48, 56, "
       "60, 72, 80, 84, 88 and 96.")
assert [n for n in CNT if CNT[n] == 8] == [24, 40, 48, 56, 60, 72, 80, 84, 88, 96]


@figure("t1-zn-root-counts", size=(FULL, 1.8), alt=ALT)
def bars(c):
    sx, sy = 0.1, 0.3
    for v in (1, 2, 4, 8):
        c.segment((0, v * sy), (NMAX * sx + 0.1, v * sy), color="light", width=0.4)
        c.label((-0.05, v * sy), str(v), pos="left", size="scriptsize")
    for n, v in CNT.items():
        x = n * sx
        c.path([(x - 0.035, 0), (x + 0.035, 0), (x + 0.035, v * sy), (x - 0.035, v * sy)], closed=True,
               color=tint("series1", 0.8), width=0.2, fill=tint("series1", 0.6))
    c.segment((0, 0), (NMAX * sx + 0.1, 0), color="ink", width=0.5)
    for n in (1, 10, 20, 30, 40, 50, 60, 70, 80, 90, 100):
        c.label((n * sx, 0), str(n), pos="below", size="scriptsize")
    c.text((NMAX * sx / 2, -0.55), r"$n$", pos="center", size="footnotesize")
