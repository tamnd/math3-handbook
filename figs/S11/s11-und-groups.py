"""S11, Chapter 6, fig:und-groups. Dividing 3x + 6 = 12 by 3 divides every term. (a) The tiles of 3x + 6 = 12.
(b) Each side cut into 3 equal groups: a group on the left is x + 2 and a group on the right is 4, so x + 2 = 4,
not x + 6 = 4. The group sizes are computed and asserted."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11 import *

from mhb.figlib import figure  # noqa: E402

A, B, R = 3, 6, 12


def side_groups(x, kinds_each, per_row):
    out = ""
    for g in range(A):
        code, w, h = tiles(x + 0.15, 0.15, kinds_each, per_row=per_row)
        out += code + loop(x, 0, x + w + 0.3, 1.75)
        x += w + 0.55
    return out, x


ALT = ("Three loops, an equals sign and three more loops. Each loop on the left holds one long tile x and 2 unit "
       "tiles, and each loop on the right holds 4 unit tiles. Below stands 3x plus 6 equals 12, each group: x plus "
       "2 equals 4.")


@figure("s11-und-groups", alt=ALT)
def tikz(_canvas) -> str:
    assert B % A == 0 and R % A == 0 and (B // A, R // A) == (2, 4)
    left, x = side_groups(0.0, ["x"] + ["1"] * (B // A), 2)
    out = left + text(x + 0.1, 0.9, "$=$", anchor="west", size="\\large")
    right, x2 = side_groups(x + 0.8, ["1"] * (R // A), 2)
    out += right
    out += text(x2 / 2, -0.4, f"${lin(A, B)} = {R}$, \\quad each group: ${lin(1, B // A)} = {R // A}$", anchor="north")
    return out
