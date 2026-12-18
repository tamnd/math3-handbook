"""N10, Chapter 4, fig:sst-cat-periods. The period of the cat map on the N by N grid against N.

The program follows the orbits of all points (i/N, j/N) under the cat map, as alg:sst-cat-period does, and takes the
least common multiple of their lengths. It checks that this equals the order of the matrix modulo N and, for N >= 3,
half the Pisano period of the Fibonacci numbers modulo N, that it never exceeds 3N, and that in this range it equals 3N
only for N = 10 and N = 50. It draws the periods for N = 2, ..., 120 with the line 3N, and checks the values quoted
in the text: 3 for N = 2, 10 for N = 5, 30 for N = 10, 150 for N = 50 and 25 for N = 101.
"""

from math import gcd

from mhb.figlib import figure, style

NMAX = 120


def grid_period(n):
    seen = [False] * (n * n)
    per = 1
    for s in range(n * n):
        if seen[s]:
            continue
        i, j, k = s // n, s % n, 0
        while True:
            seen[i * n + j] = True
            i, j = (2 * i + j) % n, (i + j) % n
            k += 1
            if i * n + j == s:
                break
        per = per // gcd(per, k) * k
    return per


def order(n):
    a, b, c, d = 1 % n, 0, 0, 1 % n
    k = 0
    while True:
        a, b, c, d = (2 * a + c) % n, (2 * b + d) % n, (a + c) % n, (b + d) % n
        k += 1
        if (a, b, c, d) == (1 % n, 0, 0, 1 % n):
            return k


def pisano(n):
    a, b, k = 0, 1, 0
    while True:
        a, b = b, (a + b) % n
        k += 1
        if (a, b) == (0, 1):
            return k


PER = {n: grid_period(n) for n in range(2, NMAX + 1)}
for n, p in PER.items():
    assert p == order(n) and p <= 3 * n
    pi = pisano(n)
    assert p == pi // gcd(pi, 2)
    if n >= 3:
        assert pi % 2 == 0 and p == pi // 2
for n, p in {2: 3, 5: 10, 10: 30, 50: 150, 4: 3, 7: 8, 11: 5}.items():
    assert PER[n] == p
assert order(101) == 25
assert [n for n, p in PER.items() if p == 3 * n] == [10, 50]

ALT = ("Dots for N from 2 to 120: the period of the cat map on the grid of N by N points, plotted against N. The "
       "dots scatter between small values and a grey line through the origin with slope 3, which they never cross; "
       "two dots, at N = 10 and 50, lie on the line.")


@figure("n10-sst-cat-periods", size=(3.6, 2.4), aspect="auto", alt=ALT)
def cat_periods(c):
    c.axes(0, 124, 0, 380, xlabel="N", ylabel="", xticks=[20, 40, 60, 80, 100, 120], yticks=[100, 200, 300],
           over=6)
    c.segment((0, 0), (124, 372), color="muted", width=style.CONSTR, dash="dashed")
    c.label((118, 354), "3N", pos="left", color="muted", size="footnotesize")
    for n, p in PER.items():
        c.point((n, p), r=1.1, color="accent" if p == 3 * n else "ink")
