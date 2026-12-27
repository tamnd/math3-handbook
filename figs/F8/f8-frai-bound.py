"""F8, Chapter 9, fig:frai-bound. The bound f(n, m) = C(n, m) 2^m (1 - 2^-m)^(n - m) for m = 1, 2, 3, 4.

The program computes f exactly with fractions. It checks the numbers of the text: f(n, m) is below 1 from n = 5, 28,
111 and 363 on, and below 0.01 from n = 13, 48, 153 and 448 on. It checks that the
curves for m = 2, 3, 4 rise and then fall, and that the curve for m = 1 only falls: f(1, 1) = f(2, 1) = 2, and the
values decrease after that. The curves are drawn in base-10 logarithms and cut at 10^-4.
"""

import math
from fractions import Fraction

from mhb.figlib import FULL, figure

NMAX, YMIN, YMAX = 500, -4, 6


def f(n, m):
    return math.comb(n, m) * 2 ** m * (1 - Fraction(1, 2 ** m)) ** (n - m)


def first_below(m, t):
    """The least n from which on f(n, m) < t, for n up to NMAX."""
    n = NMAX
    while n > m and f(n - 1, m) < t:
        n -= 1
    return n


LOGS = {m: [(n, math.log10(f(n, m))) for n in range(m, NMAX + 1)] for m in range(1, 5)}
assert [first_below(m, 1) for m in range(1, 5)] == [5, 28, 111, 363]
assert [first_below(m, Fraction(1, 100)) for m in range(1, 5)] == [13, 48, 153, 448]
for m, pts in LOGS.items():
    top = max(range(len(pts)), key=lambda i: pts[i][1])
    ys = [y for _, y in pts]
    assert all(a <= b for a, b in zip(ys[:top], ys[1:top + 1])) and all(a >= b for a, b in zip(ys[top:], ys[top + 1:]))
    assert (top > 0) == (m > 1)          # the curve for m = 1 starts at its top: f(1, 1) = f(2, 1) = 2
    assert max(ys) < YMAX

ALT = ("A graph with n from 0 to 500 across and a scale of logarithms from 10^-4 to 10^6 up. Four curves, each "
       "marked with its value 1, 2, 3 or 4 of m. The curves for m = 2, 3, 4 rise first, and all four fall. A "
       "dotted line marks the value 1. The curves cross it near n = 5, 28, 111 and 363, and the curve for m = 4 "
       "is still above 10^-4 at n = 500.")


@figure("f8-frai-bound", size=(FULL * 0.85, 2.6), aspect="auto", alt=ALT)
def bound(c):
    sx = 0.01            # one unit across is 100 values of n
    c.axes(0, NMAX * sx, YMIN, YMAX, xlabel="n", ylabel="f(n, m)", xticks=[k for k in range(0, 6)],
           xticklabels=["0", "100", "200", "300", "400", "500"], yticks=list(range(YMIN, YMAX + 1, 2)),
           yticklabels=[rf"10^{{{k}}}" for k in range(YMIN, YMAX + 1, 2)], origin=(0, YMIN), zero="")
    c.path([(0, 0), (NMAX * sx, 0)], color="muted", width=0.6, dash="dotted")
    ends = {1: (0.19, -3.0), 2: (0.45, -1.0), 3: (0.98, 1.0), 4: (1.0, 5.65)}
    for m, pts in LOGS.items():
        kept = [(n * sx, y) for n, y in pts if y >= YMIN]
        c.curve(kept, color=f"series{m}", width=1.1)
        c.label(ends[m], str(m), pos="right", size="footnotesize", color=f"series{m}", gap=2)
