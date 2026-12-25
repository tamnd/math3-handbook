"""A4, Chapter 6, fig:irrt-count. The number N_2(n) of monic irreducible polynomials of degree n over F_2.

The program computes N_2(n) for n = 1 to 12 in two ways, by Gauss's formula and, for n up to 10, by a search with
trial division, and checks that they agree with the list 2, 1, 2, 3, 6, 9, 18, 30, 56, 99, 186, 335. It also checks
the bounds (2^n - 2^(n//2 + 1))/n < N_2(n) <= 2^n/n.
"""

import math

from mhb.figlib import WIDE, figure


def gauss(n, p=2):
    s = p ** n
    for d in range(1, n):
        if n % d == 0:
            s -= d * gauss(d, p)
    return s // n


def rem(f, g):
    dg = g.bit_length()
    while f.bit_length() >= dg:
        f ^= g << (f.bit_length() - dg)
    return f


def search(n):
    count = 0
    for f in range(1 << n, 1 << (n + 1)):
        if all(rem(f, g) for d in range(1, n // 2 + 1) for g in range(1 << d, 1 << (d + 1))):
            count += 1
    return count


NS = list(range(1, 13))
N2 = [gauss(n) for n in NS]
assert N2 == [2, 1, 2, 3, 6, 9, 18, 30, 56, 99, 186, 335]
assert all(search(n) == gauss(n) for n in range(1, 11))
assert all((2 ** n - 2 ** (n // 2 + 1)) / n < gauss(n) <= 2 ** n / n for n in NS)

ALT = ("A chart with n from 1 to 12 across and a logarithmic scale up, from 1 to 1000. Dots mark N_2(n): 2, 1, 2, 3, "
       "6, 9, 18, 30, 56, 99, 186, 335. A curve shows 2^n/n. The dots for n = 2, 3 and 4 lie a little below the "
       "curve; the others lie on it or close to it.")


@figure("a4-irrt-count", size=(WIDE, 2.4), aspect="auto", alt=ALT)
def count(c):
    c.axes(0, 12.5, 0, 3, xlabel="n", ylabel="", xticks=range(0, 13, 2), yticks=[0, 1, 2, 3],
           yticklabels=["1", "10", "100", "1000"], grid=True, over=0.3)
    pts = [(t, math.log10(2 ** t / t)) for t in [1 + k * 0.05 for k in range(231)]]
    c.curve(pts, color="accent")
    c.label(pts[-1], "2^n/n", pos="above left", size="footnotesize", color="accent")
    for n, v in zip(NS, N2):
        c.point((n, math.log10(v)), color="ink", r=2.0)
    c.label((6, math.log10(9)), "N_2(n)", pos="below right", size="footnotesize")
