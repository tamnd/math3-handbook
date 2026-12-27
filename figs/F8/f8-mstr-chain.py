"""F8, Chapter 1, fig:mstr-chain. The orders with steps of length 1, 1/2, 1/4, 1/8 between 0 and 2, and their union.

The program works with exact fractions. It checks that each row contains the row above it, that 0 and 2^-n are
neighbors in row n and not in row n + 1, that x -> 2^n x maps row n onto consecutive integers, and that between two
neighbors of the last row that is drawn there is a point of a later row.
"""

from fractions import Fraction as Q

from mhb.figlib import FULL, figure

ROWS = [[Q(k, 2 ** n) for k in range(2 * 2 ** n + 1)] for n in range(4)]


def neighbors(row, x, y):
    return x < y and not any(x < z < y for z in row)


for n, row in enumerate(ROWS):
    assert [2 ** n * x for x in row] == list(range(len(row)))
    assert neighbors(row, Q(0), Q(1, 2 ** n))
    if n:
        assert set(ROWS[n - 1]) <= set(row) and not neighbors(row, Q(0), Q(1, 2 ** (n - 1)))
assert all(((x + y) / 2).denominator == 16 for x, y in zip(ROWS[3], ROWS[3][1:]))

ALT = ("Five horizontal lines between 0 and 2. The first four carry 3, 5, 9 and 17 points at equal distances 1, 1/2, "
       "1/4 and 1/8. Points that are new in a row are colored. The last line is a thick band that stands for the "
       "union, where the points are dense.")


@figure("f8-mstr-chain", size=(FULL * 0.95, 2.4), alt=ALT)
def chain(c):
    w, dy = 3.4, 0.72
    names = [r"\mathbb{Z}", r"\frac{1}{2}\mathbb{Z}", r"\frac{1}{4}\mathbb{Z}", r"\frac{1}{8}\mathbb{Z}"]
    for n, row in enumerate(ROWS):
        y = -dy * n
        c.segment((-0.3, y), (2 * w + 0.3, y), color="muted", width=0.6)
        for x in row:
            new = n > 0 and x not in ROWS[n - 1]
            c.point((float(x) * w, y), r=2.0, color="accent" if new else "ink")
        c.label((-0.45, y), names[n], pos="left", size="footnotesize", gap=2)
    y = -dy * 4 - 0.12
    c.segment((-0.3, y), (2 * w + 0.3, y), color="accent", width=3.2)
    c.label((-0.45, y), r"\bigcup_n 2^{-n}\mathbb{Z}", pos="left", size="footnotesize", gap=2)
    for x in (0, 1, 2):
        c.label((x * w, 0), str(x), pos="above", size="footnotesize", gap=4)
