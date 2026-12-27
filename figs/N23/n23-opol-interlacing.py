"""N23, Chapter 8, fig:opol-interlacing. The zeros of the Legendre polynomials of the degrees 1 to 8.

The zeros come from bisection between the zeros of the degree before, so the program checks the interlacing at each step.
"""

import math

from mhb.figlib import FULL, figure

N = 8


def legendre(n, x):
    a, b = 1.0, x
    if n == 0:
        return a
    for k in range(1, n):
        a, b = b, ((2 * k + 1) * x * b - k * a) / (k + 1)
    return b


def zeros(n, before):
    ends, out = [-1.0, *before, 1.0], []
    for lo, hi in zip(ends, ends[1:]):
        s = legendre(n, lo)
        assert s * legendre(n, hi) < 0
        for _ in range(60):
            mid = (lo + hi) / 2
            if legendre(n, mid) * s > 0:
                lo = mid
            else:
                hi = mid
        out.append((lo + hi) / 2)
    return out


ROWS = [[]]
for _n in range(1, N + 1):
    ROWS.append(zeros(_n, ROWS[-1]))
assert all(len(r) == n for n, r in enumerate(ROWS))
assert abs(ROWS[2][1] - 1 / math.sqrt(3)) < 1e-12 and abs(ROWS[3][2] - math.sqrt(0.6)) < 1e-12
assert abs(ROWS[8][7] - 0.9602898565) < 1e-9

ALT = ("Eight rows of dots on the interval from -1 to 1. The first row has one dot at 0, and each row has one dot more than the row "
       "above it. Each dot of a row is between two dots of the next row. The dots are symmetric to 0, and in the lower rows "
       "they are closer together near the ends.")


@figure("n23-opol-interlacing", size=(FULL * 0.9, 2.5), aspect="auto", alt=ALT)
def interlacing(c):
    c.view(-1.15, 1.08, -N - 1.1, -0.5)
    for n in range(1, N + 1):
        c.segment((-1, -n), (1, -n), color="light", width=0.6)
        c.label((-1.03, -n), f"p_{n}", pos="left", size="scriptsize", gap=2)
    for x in (-1, 0, 1):
        c.segment((x, -0.6), (x, -N - 0.45), color="muted", width=0.5, dash="dashed")
        c.label((x, -N - 0.45), f"{x}", pos="below", size="scriptsize", gap=2)
    for n in range(1, N + 1):
        c.points([(x, -n) for x in ROWS[n]], color="series1", r=1.8)
