"""S12, Chapter 4, fig:mov-two-flips. Two flips make one move. (a) The flip in m (x = 1.6) and then the flip in the
parallel line n (x = 3.6) take the flag to the flag slid by 4, twice the distance 2 of the lines. (b) The flip in m
and then the flip in n, where n makes an angle of 40 degrees with m at O, take the flag to the flag turned about O
through 80 degrees.

Method: the images are computed with the formula of a flip. The code checks that the second image is the slide
by (4, 0) of the start in (a) and the turn through 80 degrees about O in (b), and that the first image has the
other sense.
"""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s12kit_mov import FLAG, MIDDLE, area, close, draw_shape, flip, mirror, slide, turn  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

F1 = [flip(p, (1.6, 0), (1.6, 1)) for p in FLAG]
F2 = [flip(p, (3.6, 0), (3.6, 1)) for p in F1]
assert all(close(q, slide(p, (4, 0))) for p, q in zip(FLAG, F2))
assert area(FLAG) > 0 and area(F1) < 0 and area(F2) > 0

O = (0.0, 0.0)
N = (math.cos(math.radians(40)), math.sin(math.radians(40)))
G = [slide(p, (1.6, 0.3)) for p in FLAG]
G1 = [flip(p, O, (1, 0)) for p in G]
G2 = [flip(p, O, N) for p in G1]
assert all(close(q, turn(p, O, 80)) for p, q in zip(G, G2))
assert area(G1) < 0 and area(G2) > 0


@figure("s12-mov-two-flips", size=(WIDE, 2.6), panels=2, share=False, alt="Two pictures. In the first two parallel dashed lines m and n, a flag, its mirror image in m, and the mirror image of that in n, which is the first flag slid to the right. In the second two dashed lines m and n that meet at O at 40 degrees, a flag, its mirror image in m, and the mirror image of that in n, which is the first flag turned about O through 80 degrees.")
def mov_two_flips(a, b):
    mirror(a, (1.6, -0.6), (1.6, 2.4), "m", pos="above")
    mirror(a, (3.6, -0.6), (3.6, 2.4), "n", pos="above")
    draw_shape(a, FLAG)
    draw_shape(a, F1, fill=MIDDLE)
    draw_shape(a, F2, image=True)
    a.arrow((0.0, -0.4), (4.0, -0.4), label="4", pos="below", at=0.5)
    a.caption = "parallel lines: a slide"

    mirror(b, (-0.3, 0), (4.0, 0), "m", pos="right")
    mirror(b, (-0.3 * N[0], -0.3 * N[1]), (4.0 * N[0], 4.0 * N[1]), "n", pos="above right")
    draw_shape(b, G)
    draw_shape(b, G1, fill=MIDDLE)
    draw_shape(b, G2, image=True)
    b.angle(O, (1, 0), N, label="40^\\circ", r=20)
    b.point(O, "O", pos="below left")
    b.caption = "crossing lines: a turn"
