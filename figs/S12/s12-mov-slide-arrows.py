"""S12, Chapter 4, fig:mov-slide-arrows. A slide by the arrow (3, 1). The arrows from the corners A, B, C of a flag
and from a point P outside it to their images are all the same arrow: the same length and the same direction.

Method: each image is the point plus (3, 1). The code checks that the four arrows have the same length, that each
pair of arrows is parallel (the cross product is 0), and that the flag keeps its sides.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s12kit_mov import FLAG, dist, draw_shape, same_sides, slide  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

V = (3.0, 1.0)
A, B, C = FLAG[0], FLAG[3], FLAG[5]
P = (-0.8, 0.3)
IM = [slide(p, V) for p in FLAG]
ARROWS = [(q, slide(q, V)) for q in (A, B, C, P)]

assert same_sides(FLAG, IM)
for p, q in ARROWS:
    assert abs(dist(p, q) - dist((0, 0), V)) < 1e-9
    assert abs((q[0] - p[0]) * V[1] - (q[1] - p[1]) * V[0]) < 1e-9


@figure("s12-mov-slide-arrows", size=(WIDE, 1.9), alt="A flag and the same flag moved 3 to the right and 1 up. Four equal arrows, all parallel, go from the corners A, B, C and from a point P to their images A prime, B prime, C prime and P prime.")
def mov_slide_arrows(c):
    draw_shape(c, FLAG)
    draw_shape(c, IM, image=True)
    for p, q in ARROWS:
        c.arrow(p, q, color="muted")
    for p, s, pos in ((A, "A", "below left"), (B, "B", "below right"), (C, "C", "above left"), (P, "P", "left")):
        c.point(p, s, pos=pos)
        c.point(slide(p, V), s + "'", pos={"A": "below right", "B": "right", "C": "above", "P": "below right"}[s])
