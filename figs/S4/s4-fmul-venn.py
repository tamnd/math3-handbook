"""S4, Chapter 8, fig:s4-fmul-venn. Two loops that overlap. The left loop holds the factors of 24 and the right loop
the factors of 36. The common factors 1, 2, 3, 4, 6 and 12 are in the part where the loops overlap; 8 and 24 are only
in the left loop, and 9, 18 and 36 only in the right loop.

Method: the factors come from the kit; the code splits them into the three parts with set operations, checks that the
common factors are 1, 2, 3, 4, 6 and 12 and that the largest is 12, and places the numbers of each part in a grid.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s4kit_fmul import LIGHT, factors  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402
from mhb.figlib.school import kid  # noqa: E402

A, B = 24, 36
FA, FB = set(factors(A)), set(factors(B))
BOTH, ONLY_A, ONLY_B = sorted(FA & FB), sorted(FA - FB), sorted(FB - FA)
assert BOTH == [1, 2, 3, 4, 6, 12] and max(BOTH) == 12
assert ONLY_A == [8, 24] and ONLY_B == [9, 18, 36]
R, D = 1.15, 1.3   # radius of each loop, distance between the centres


def place(c, nums, x, cols=2, dy=0.42):
    rows = -(-len(nums) // cols)
    for k, n in enumerate(nums):
        r, j = divmod(k, cols)
        xx = x + (j - (min(cols, len(nums) - r * cols) - 1) / 2) * 0.42
        c.label((xx, (rows - 1) / 2 * dy - r * dy), str(n), pos="center", size="large")


@figure("s4-fmul-venn", size=(WIDE, 2.5), alt="Two overlapping loops. Over the left loop: factors of 24. Over the right loop: factors of 36. In the overlap: 1, 2, 3, 4, 6 and 12. In the left loop only: 8 and 24. In the right loop only: 9, 18 and 36.")
def venn(c):
    kid(c)
    c.circle((0, 0), R, color="ink", width=0.9, fill=LIGHT, opacity=0.6)
    c.circle((D, 0), R, color="ink", width=0.9, fill=LIGHT, opacity=0.6)
    c.label((-0.3, R + 0.05), "\\text{factors of } 24", pos="above", size="normalsize")
    c.label((D + 0.3, R + 0.05), "\\text{factors of } 36", pos="above", size="normalsize")
    place(c, BOTH, D / 2, cols=2)
    place(c, ONLY_A, -0.55, cols=1)
    place(c, ONLY_B, D + 0.55, cols=1)
