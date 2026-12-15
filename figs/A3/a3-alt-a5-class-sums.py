"""A3, Chapter 6, fig:alt-a5-class-sums. Why no union of classes of A_5 with the identity has a size that divides 60.

A normal subgroup of A_5 is a union of conjugacy classes that contains the class {e} of size 1. The other classes
have the sizes 15, 20, 12 and 12. The program forms the 16 sums 1 + (the sizes of a set of the other classes), marks
them on a line from 0 to 60, and marks the divisors of 60 above the line. Only the sums 1 and 60 are divisors.
"""

import itertools

from mhb.figlib import FULL, figure

SIZES = [15, 20, 12, 12]
SUMS = sorted({1 + sum(c) for r in range(5) for c in itertools.combinations(SIZES, r)})
DIV = [d for d in range(1, 61) if 60 % d == 0]
assert SUMS == [1, 13, 16, 21, 25, 28, 33, 36, 40, 45, 48, 60]
assert [s for s in SUMS if s in DIV] == [1, 60]

ALT = ("A number line from 0 to 60. Above it, small marks at the divisors of 60: 1, 2, 3, 4, 5, 6, 10, 12, 15, 20, "
       "30 and 60. Below it, dots at the possible sizes of a union of classes of A5 that contains the identity: 1, "
       "13, 16, 21, 25, 28, 33, 36, 40, 45, 48 and 60. Only 1 and 60 appear in both rows, and they are boxed.")


@figure("a3-alt-a5-class-sums", size=(FULL, 1.2), aspect="auto", alt=ALT)
def sums(c):
    sx = 0.1
    c.segment((0, 0), (60 * sx, 0), color="ink", width=0.6)
    for x in range(0, 61, 10):
        c.segment((x * sx, -0.06), (x * sx, 0.06), color="ink", width=0.5)
    for d in DIV:
        c.point((d * sx, 0.35), color="series1", r=1.6)
    for d in DIV:
        if d >= 10 or d == 1:
            c.label((d * sx, 0.35), str(d), pos="above", size="scriptsize", color="series1")
    for s in SUMS:
        c.point((s * sx, -0.35), color="series2", r=1.6)
        c.label((s * sx, -0.35), str(s), pos="below", size="scriptsize", color="series2")
    for s in (1, 60):
        c.rounded_rect(s * sx - 0.15, -0.7, s * sx + 0.15, 0.75, 0.08, color="ink", width=0.6)
    c.text((61.5 * sx, 0.35), "divisors of 60", pos="right", size="scriptsize", color="series1")
    c.text((61.5 * sx, -0.35), r"sums $1 + \dots$", pos="right", size="scriptsize", color="series2")
