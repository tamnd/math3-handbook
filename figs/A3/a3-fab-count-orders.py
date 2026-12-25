"""A3, Chapter 8, fig:fab-count-orders. The number of abelian groups of order n, for n = 1, ..., 100.

For n = p_1^(a_1) ... p_r^(a_r) the number is the product of the numbers of partitions of the exponents a_i. Bars of
height 1 belong to the square-free n. The highest bar is n = 64 = 2^6, with 11 groups. The program computes the counts
and checks a few values.
"""

from mhb.figlib import FULL, figure


def npart(n):
    p = [1] + [0] * n
    for k in range(1, n + 1):
        for m in range(k, n + 1):
            p[m] += p[m - k]
    return p[n]


def count(n):
    c, p = 1, 2
    while n > 1:
        a = 0
        while n % p == 0:
            n //= p
            a += 1
        c *= npart(a)
        p += 1
    return c


C = {n: count(n) for n in range(1, 101)}
assert C[64] == 11 and C[72] == 6 and C[32] == 7 and C[96] == 7 and C[16] == 5 and C[8] == 3 and C[30] == 1
assert max(C.values()) == 11 and [n for n in C if C[n] == 11] == [64]
assert [n for n in C if C[n] == 7] == [32, 96] and [n for n in C if C[n] == 5] == [16, 48, 80, 81]

ALT = ("A bar chart of the number of abelian groups of order n for n from 1 to 100. Most bars have height 1 or 2. "
       "The tallest bar is at n = 64 with height 11; the next are at 32 and 96 with height 7, then 72 with height 6, "
       "and 16, 48, 80 and 81 with height 5.")

SX, SY = 0.1, 0.3


@figure("a3-fab-count-orders", size=(FULL, 1.9), alt=ALT)
def counts(c):
    for n, h in C.items():
        x = SX * n
        c.region([(x - 0.04, 0), (x + 0.04, 0), (x + 0.04, SY * h), (x - 0.04, SY * h)],
                 color="series1" if h > 1 else "muted", k=0.15 if h > 1 else 0.45)
    c.segment((0, 0), (SX * 101, 0), color="ink", width=0.5)
    c.segment((0, 0), (0, SY * 11.5), color="ink", width=0.5)
    for n in (1, 10, 20, 30, 40, 50, 60, 70, 80, 90, 100):
        c.tick((SX * n, 0), length=2.0)
        c.label((SX * n, 0), str(n), pos="below", size="scriptsize")
    for h in (1, 3, 5, 7, 9, 11):
        c.segment((-0.08, SY * h), (0, SY * h), color="ink", width=0.5)
        c.label((-0.08, SY * h), str(h), pos="left", size="scriptsize")
    for n in (32, 64, 96):
        c.label((SX * n, SY * C[n]), str(n), pos="above", size="tiny", color="series1")
    c.label((SX * 50, -0.75), "n", pos="center", size="footnotesize")
