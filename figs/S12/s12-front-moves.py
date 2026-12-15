"""S12, front matter, fig:s12-front-moves. The four moves of the book on one flag with no symmetry: (a) a slide by
the arrow (3, 0.5); (b) a flip in the vertical line x = 1.8; (c) a quarter turn counterclockwise about the foot
of the pole; (d) a stretch from a point with the factor 2.

Method: each image is computed from the corners of the flag by the formula of its move. The code checks that the
slide, the flip and the turn keep every side, that the flip changes the sense of the corners (the signed area
changes its sign) while the slide and the turn keep it, and that the stretch doubles each side and multiplies the
area by 4.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s12kit_front import FLAG, area, draw_flag, flip_x, sides, slide, stretch, turn  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

V = (2.4, 0.5)
MIRROR = 1.7
CENTRE = (2.0, 0.0)
SC, K = (-1.5, -0.2), 2.0

slid = [slide(p, V) for p in FLAG]
flipped = [flip_x(p, MIRROR) for p in FLAG]
start_t = [slide(p, (2.0, 0.0)) for p in FLAG]
turned = [turn(p, CENTRE, 90) for p in start_t]
stretched = [stretch(p, SC, K) for p in FLAG]

for img in (slid, flipped, turned):
    assert all(abs(a - b) < 1e-9 for a, b in zip(sides(FLAG), sides(img)))
assert area(slid) > 0 and area(turned) > 0 and area(FLAG) > 0 and area(flipped) < 0
assert all(abs(b - K * a) < 1e-9 for a, b in zip(sides(FLAG), sides(stretched)))
assert abs(area(stretched) - K * K * area(FLAG)) < 1e-9


@figure("s12-front-moves", size=(WIDE, 2.2), panels=4, share=False, alt="Four copies of a small flag. In the first the flag slides along an arrow. In the second it is flipped in a dashed line. In the third it turns a quarter turn about a point. In the fourth it is stretched from a point to twice its size.")
def front_moves(a, b, c, d):
    draw_flag(a, FLAG)
    draw_flag(a, slid, image=True)
    a.arrow((0.0, -0.4), slide((0.0, -0.4), V), color="ink")
    a.caption = "slide"

    draw_flag(b, FLAG)
    draw_flag(b, flipped, image=True)
    b.segment((MIRROR, -0.3), (MIRROR, 2.3), color="muted", dash="dashed")
    b.caption = "flip"

    draw_flag(c, start_t)
    draw_flag(c, turned, image=True)
    c.point(CENTRE)
    c.arc(CENTRE, 2.4, 80, 160, color="ink", arrow="->")
    c.caption = "turn"

    draw_flag(d, FLAG)
    draw_flag(d, stretched, image=True)
    d.point(SC)
    for p in (FLAG[0], FLAG[3], FLAG[5]):
        d.segment(SC, stretch(p, SC, K), color="muted", dash="dashed")
    d.caption = "stretch"
