"""S12, Chapter 4, fig:mov-two-slides. A slide by (4, 0) and then a slide by (-1, 3) take a flag to the same place
as one slide by (3, 3). The two arrows end to end make the dashed arrow.

Method: the images are computed with the rule of a slide. The code checks that the second image is the slide of
the start by (4 - 1, 0 + 3), that the three flags do not overlap, and that each keeps the sides of the start.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s12kit_mov import FLAG, MIDDLE, close, draw_shape, same_sides, slide  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

U, W = (4.0, 0.0), (-1.0, 3.0)
F1 = [slide(p, U) for p in FLAG]
F2 = [slide(p, W) for p in F1]
assert all(close(p, slide(q, (U[0] + W[0], U[1] + W[1]))) for p, q in zip(F2, FLAG))
assert same_sides(FLAG, F1) and same_sides(FLAG, F2)
assert max(x for x, _ in FLAG) < min(x for x, _ in F1) and max(y for _, y in F1) <= min(y for _, y in F2)


@figure("s12-mov-two-slides", size=(WIDE, 2.4), alt="Three copies of a flag. An arrow (4, 0) goes from the foot of the first to the foot of the second, an arrow (-1, 3) from the second to the third, and a dashed arrow (3, 3) from the first straight to the third.")
def mov_two_slides(c):
    draw_shape(c, FLAG)
    draw_shape(c, F1, fill=MIDDLE)
    draw_shape(c, F2, image=True)
    o, p, q = FLAG[0], F1[0], F2[0]
    c.arrow(o, p, label="(4, 0)", pos="below", at=0.5)
    c.arrow(p, q, label="(-1, 3)", pos="left", at=0.5)
    c.arrow(o, q, dash="dashed", label="(3, 3)", pos="above left", at=0.55)
