"""S12, Chapter 4, fig:mov-opening. A border printed with one stamp: four copies of a small flag in a strip. Copy 2
is copy 1 slid to the right, copy 3 is copy 2 flipped in a vertical line, and copy 4 is copy 3 turned through a
half turn.

Method: each copy is computed from the corners of the one before it by the formula of its move. The code checks
that every copy has the sides of the stamp, that the flip changes the sense of the corners (the signed area changes
its sign), that the slide and the half turn keep it, and that the copies do not overlap.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s12kit_mov import FLAG, area, draw_shape, flip, same_sides, slide, turn  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

c1 = list(FLAG)
c2 = [slide(p, (2.6, 0.0)) for p in c1]
c3 = [flip(p, (4.4, 0.0), (4.4, 1.0)) for p in c2]
c4 = [turn(p, (6.9, 1.0), 180) for p in c3]
COPIES = [c1, c2, c3, c4]

for cp in COPIES:
    assert same_sides(FLAG, cp)
assert area(c1) > 0 and area(c2) > 0 and area(c3) < 0 and area(c4) < 0
for left, right in zip(COPIES, COPIES[1:]):
    assert max(x for x, _ in left) < min(x for x, _ in right)


@figure("s12-mov-opening", size=(WIDE, 1.5), alt="A strip with four copies of a small flag on a pole, numbered 1 to 4. Copy 2 looks like copy 1. Copy 3 points the other way. Copy 4 hangs upside down and points the other way again.")
def mov_opening(c):
    c.polygon([(-0.5, -0.75), (9.3, -0.75), (9.3, 2.35), (-0.5, 2.35)], color="muted", width=0.6)
    for k, cp in enumerate(COPIES):
        draw_shape(c, cp, image=k > 0)
        xs = [x for x, _ in cp]
        c.text(((min(xs) + max(xs)) / 2, -0.45), str(k + 1))
