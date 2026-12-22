"""T2, Chapter 5, fig:geon-discriminants. The bound (pi/4)^(2 r2) (n^n/n!)^2 and the smallest |d_K| in degree 2, 3, 4.

The smallest values are the table of Section 5.8. The program checks that each is the absolute value of the discriminant
of the polynomial in the table, by the resultant of f and f', and that the bound is below it.
"""

import math
from fractions import Fraction

from mhb.figlib import WIDE, figure

ROWS = [((0, 1), 3, (1, 1, 1)), ((2, 0), 5, (1, -1, -1)), ((1, 1), 23, (1, 0, -1, -1)), ((3, 0), 49, (1, 1, -2, -1)),
        ((0, 2), 117, (1, -1, -1, 1, 1)), ((2, 1), 275, (1, -1, 0, 2, -1)), ((4, 0), 725, (1, -1, -3, 1, 1))]


def det(m):
    m, d = [[Fraction(x) for x in r] for r in m], Fraction(1)
    for i in range(len(m)):
        p = next((r for r in range(i, len(m)) if m[r][i]), None)
        if p is None:
            return 0
        if p != i:
            m[i], m[p], d = m[p], m[i], -d
        d *= m[i][i]
        for r in range(i + 1, len(m)):
            q = m[r][i] / m[i][i]
            m[r] = [x - q * y for x, y in zip(m[r], m[i])]
    return d


def disc(f):
    n = len(f) - 1
    g = [(n - i) * f[i] for i in range(n)]
    syl = [[0] * i + list(f) + [0] * (n - 2 - i) for i in range(n - 1)]
    syl += [[0] * i + g + [0] * (n - 1 - i) for i in range(n)]
    return (-1) ** (n * (n - 1) // 2) * det(syl)


def lower(r1, r2):
    n = r1 + 2 * r2
    return (math.pi / 4) ** (2 * r2) * (n ** n / math.factorial(n)) ** 2


for (r1, r2), d, f in ROWS:
    assert len(f) - 1 == r1 + 2 * r2 and disc(f) == (-1) ** r2 * d and lower(r1, r2) < d
assert [round(lower(*r[0]), 2) for r in ROWS] == [2.47, 4.0, 12.49, 20.25, 43.29, 70.18, 113.78]

ALT = ("Seven columns on a logarithmic scale from 1 to 1000. In each a hollow dot is the lower bound, and a full dot "
       "above it is the smallest absolute value of a discriminant. The values are 3 and 5 in degree 2, 23 and 49 in degree 3, "
       "and 117, 275 and 725 in degree 4. The distance between the two dots grows with the degree.")
XS = (1, 2, 3.6, 4.6, 6.2, 7.2, 8.2)


@figure("t2-geon-discriminants", size=(WIDE * 1.1, 3.0), aspect="auto", alt=ALT)
def plot(c):
    c.segment((0, 0), (0, 3.1), color="ink", width=0.5)
    c.segment((0, 0), (9, 0), color="ink", width=0.5)
    for k in range(4):
        c.tick((0, k), (1, 0))
        c.label((0, k), str(10 ** k), pos="left", size="footnotesize", gap=4)
        if k:
            c.segment((0, k), (9, k), color="light", width=0.4)
    for x, ((r1, r2), d, f) in zip(XS, ROWS):
        lo, hi = math.log10(lower(r1, r2)), math.log10(d)
        c.segment((x, lo), (x, hi), color="muted", width=0.6)
        c.point((x, lo), color="ink", hollow=True, r=2.2)
        c.point((x, hi), color="accent", r=2.2)
        c.label((x, hi), str(d), pos="right" if d == 725 else "above", color="accent", size="footnotesize", gap=4)
        c.label((x, 0), f"({r1}, {r2})", pos="below", size="footnotesize", gap=4)
    c.text((1.5, -0.33), "degree 2", pos="below", size="footnotesize")
    c.text((4.1, -0.33), "degree 3", pos="below", size="footnotesize")
    c.text((7.2, -0.33), "degree 4", pos="below", size="footnotesize")
