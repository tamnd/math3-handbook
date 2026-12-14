"""F1, Chapter 4, fig:sets-opening. The divisors of 12 and the divisors of 18, as two overlapping sets.

A = {1, 2, 3, 4, 6, 12} and B = {1, 2, 3, 6, 9, 18}. The method: the program computes both sets of divisors, puts
each number in the region of its membership (in A only, in both, in B only), and checks that each number sits inside
its region at a distance of at least 0.25 from every circle. The common part {1, 2, 3, 6} is shaded: it is the set
of the divisors of 6.
"""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _f1 import inside, outlines, region_center, shade  # noqa: E402

from mhb.figlib import figure  # noqa: E402

A = {d for d in range(1, 13) if 12 % d == 0}
B = {d for d in range(1, 19) if 18 % d == 0}
assert A == {1, 2, 3, 4, 6, 12} and B == {1, 2, 3, 6, 9, 18}
assert A & B == {d for d in range(1, 7) if 6 % d == 0}

CA, CB = ((0.0, 0.0), 1.5), ((1.7, 0.0), 1.5)
CIRCLES = [CA, CB]
BOX = (-1.6, 3.3, -1.6, 1.6)


def spots(pattern, n):
    """n places in the region of the pattern: a short column round its centre, each well inside."""
    cx, cy = region_center(CIRCLES, pattern, BOX)
    rows = math.ceil(n / 2) if pattern == (True, True) else n
    cols = 2 if pattern == (True, True) else 1
    out = []
    for k in range(n):
        r, q = divmod(k, cols)
        x = cx + (q - (cols - 1) / 2) * 0.42
        y = cy + ((rows - 1) / 2 - r) * 0.48
        out.append((x, y))
    for p in out:
        assert all(inside(c, p) == s for c, s in zip(CIRCLES, pattern))
        assert min(abs(math.hypot(p[0] - c[0][0], p[1] - c[0][1]) - c[1]) for c in CIRCLES) > 0.25
    return out


ALT = ("Two overlapping circles named A and B. A holds 4 and 12 on its own; B holds 9 and 18 on its own; the shaded "
       "overlap holds 1, 2, 3 and 6.")


@figure("f1-sets-opening", size=(3.0, 2.0), alt=ALT)
def opening(c):
    shade(c, CIRCLES, (True, True), k=0.75)
    outlines(c, CIRCLES, names=("A", "B"), name_at=((-1.25, 1.3), (2.95, 1.3)))
    for pattern, nums in (((True, False), sorted(A - B)), ((True, True), sorted(A & B)),
                          ((False, True), sorted(B - A))):
        for p, n in zip(spots(pattern, len(nums)), nums):
            c.label(p, str(n), pos="center")
