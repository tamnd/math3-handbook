"""A5, Chapter 11, fig:aclo-diagonal. Cantor's diagonal argument run on the list of algebraic numbers.

The list of the text: stage h of the enumeration takes the integer polynomials of degree 1 to h with coefficients in
{-h, ..., h} and outputs their new real roots in increasing order. The first numbers in (0, 1) are the 7 numbers of
stage 2 and then the least new number of stage 3, the root 0.2530... of 3x^3 + 3x^2 + 3x - 1. The program recomputes
the stages, takes the first eight numbers in (0, 1), reads off their first eight decimal digits and builds the
diagonal number by the rule a -> a + 1 for a <= 7 and a -> 1 for a >= 8.
"""

import itertools
import math
from decimal import Decimal, getcontext

import numpy as np

from mhb.figlib import figure, tint


def roots(h):
    out = set()
    for deg in range(1, h + 1):
        for cs in itertools.product(range(-h, h + 1), repeat=deg + 1):
            if cs[0] <= 0:
                continue
            for z in np.roots(cs):
                if abs(z.imag) < 1e-7:
                    out.add(round(float(z.real), 7))
    return out


S1, S2, S3 = roots(1), roots(2), roots(3)
assert sorted(S1) == [-1.0, 0.0, 1.0] and len(S2 - S1) == 28
NEW2 = sorted(x for x in S2 - S1 if 0 < x < 1)
NEW3 = sorted(x for x in S3 - S2 if 0 < x < 1)
assert len(NEW2) == 7

getcontext().prec = 30
EXACT = [(Decimal(3).sqrt() - 1) / 2, Decimal(2).sqrt() - 1, Decimal(1) / 2, (Decimal(5).sqrt() - 1) / 2,
         Decimal(2).sqrt() / 2, Decimal(3).sqrt() - 1, (Decimal(17).sqrt() - 1) / 4]
assert all(abs(float(e) - x) < 1e-6 for e, x in zip(EXACT, NEW2))
# the least new number of stage 3 in (0, 1): the real root of 3x^3 + 3x^2 + 3x - 1, refined by bisection
lo, hi = Decimal("0.25"), Decimal("0.26")
for _ in range(90):
    mid = (lo + hi) / 2
    if 3 * mid ** 3 + 3 * mid ** 2 + 3 * mid - 1 < 0:
        lo = mid
    else:
        hi = mid
assert abs(float(lo) - NEW3[0]) < 1e-6
NUMS = EXACT + [lo]
NAMES = [r"\tfrac{\sqrt3 - 1}{2}", r"\sqrt2 - 1", r"\tfrac12", r"\tfrac{\sqrt5 - 1}{2}", r"\tfrac{\sqrt2}{2}",
         r"\sqrt3 - 1", r"\tfrac{\sqrt{17} - 1}{4}", r"3x^3 + 3x^2 + 3x = 1"]
DIGITS = [str(int(x * 10 ** 8)).zfill(8) for x in NUMS]
assert DIGITS[0] == "36602540" and DIGITS[7] == "25307658"
DIAG = [int(DIGITS[k][k]) for k in range(8)]
assert DIAG == [3, 1, 0, 0, 0, 0, 4, 8]
NEWD = [a + 1 if a <= 7 else 1 for a in DIAG]
assert "".join(map(str, NEWD)) == "42111151" and all(a != b for a, b in zip(NEWD, DIAG))

ALT = ("A table of eight rows. Each row names an algebraic number between 0 and 1, from (root 3 minus 1)/2 down to "
       "the root of 3x cubed plus 3x squared plus 3x equals 1, and writes out its first eight decimal digits: "
       "0.36602540, 0.41421356, 0.50000000, 0.61803398, 0.70710678, 0.73205080, 0.78077640 and 0.25307658. The "
       "diagonal digits 3, 1, 0, 0, 0, 0, 4, 8 are boxed. Below a line, the new number 0.42111151 differs from row k "
       "in digit k.")


@figure("a5-aclo-diagonal", size=(5.1, 3.2), alt=ALT)
def diagonal(c):
    dx, dy, x0 = 0.36, 0.4, 0.75
    for k in range(8):
        y = -dy * k
        c.label((-0.2, y), NAMES[k], pos="left", size="footnotesize")
        c.label((x0 - 0.35, y), "0.", pos="center", size="footnotesize")
        for j, ch in enumerate(DIGITS[k]):
            x = x0 + dx * j
            if j == k:
                c.rounded_rect(x - 0.17, y - 0.18, x + 0.17, y + 0.18, 0.05, color="accent", width=0.6,
                               fill=tint("accent", 0.88))
            c.label((x, y), ch, pos="center", size="footnotesize", color="accent" if j == k else "ink")
        c.label((x0 + dx * 8, y), r"\dots", pos="center", size="footnotesize", color="muted")
    yl = -dy * 8 + 0.1
    c.segment((-0.1, yl), (x0 + dx * 8.4, yl), color="muted", width=0.5)
    y = yl - 0.32
    c.text((-0.2, y), "new number", pos="left", size="footnotesize", color="accent")
    c.label((x0 - 0.35, y), "0.", pos="center", size="footnotesize", color="accent")
    for j, a in enumerate(NEWD):
        c.label((x0 + dx * j, y), str(a), pos="center", size="footnotesize", color="accent")
    c.label((x0 + dx * 8, y), r"\dots", pos="center", size="footnotesize", color="muted")
    c.view(-2.4, 4.2, y - 0.3, 0.3)
