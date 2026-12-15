"""S7, Chapter 1, fig:pla-practice-angles. Eight angles a to h for exercise exr:pla-sort: a 40, b 90, c 140,
d 180, e 70, f 90, g 110 and h 20 degrees, each turned a different way. The arms all have the same length.

Method: each angle is (first arm direction, turn); the asserts sort them into the four kinds that the solution
gives.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_pla import arc, arms, kid, polar  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

ANGLES = {"a": (0, 40), "b": (30, 90), "c": (20, 140), "d": (0, 180), "e": (100, 70), "f": (200, 90),
          "g": (-30, 110), "h": (45, 20)}
CENTRES = {n: ((k % 4) * 3.3 + 1.4, 3.0 if k < 4 else 0.0) for k, n in enumerate(ANGLES)}


def kind(t):
    return "acute" if t < 90 else "right" if t == 90 else "obtuse" if t < 180 else "straight"


assert [n for n in ANGLES if kind(ANGLES[n][1]) == "acute"] == ["a", "e", "h"]
assert [n for n in ANGLES if kind(ANGLES[n][1]) == "right"] == ["b", "f"]
assert [n for n in ANGLES if kind(ANGLES[n][1]) == "obtuse"] == ["c", "g"]


@figure("s7-pla-practice-angles", size=(FULL, 2.3), alt="Eight angles named a to h, in two rows of four. They open by different amounts and point in different directions. Two of them have a right angle mark.")
def pla_practice_angles(c):
    kid(c, "normalsize")
    for n, (d0, t) in ANGLES.items():
        v = CENTRES[n]
        if t == 180:
            c.segment(polar(v, 1.2, d0), polar(v, 1.2, d0 + 180), width=0.9)
            c.path(arc(v, 0.4, d0, d0 + 180), color="accent", width=0.9)
            c.point(v, r=1.6)
        else:
            arms(c, v, d0, d0 + t, r=1.2, mark=0.4, right=(t == 90))
        c.label((v[0] - 1.45, v[1] + 1.0), n, pos="center", math=True)
