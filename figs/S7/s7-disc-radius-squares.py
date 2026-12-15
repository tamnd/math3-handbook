"""S7, Chapter 9, fig:disc-radius-squares. Radius squares. (a) The square round a circle is made of 4 radius squares,
each r by r. The circle covers all of them except the 4 corners. (b) The circle covers about 3.14 radius squares:
3 whole radius squares and a strip that is 0.14 of one more.

Method: r = 2. In (a) the dashed lines through the centre cut the outer square into 4 squares of 2 x 2. In (b) three
squares of 2 x 2 stand side by side, with a strip 0.14 x 2 = 0.28 wide and 2 high. The asserts check that the four
corner pieces of (a) together make 4 r r - 3.14 r r = 0.86 r r, and that the pieces of (b) make 3.14 r r.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_disc import LIGHT, PALE, PI, SHADE, circ, close, kid, shoelace  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

R = 2.0
OUT = [(R, R), (-R, R), (-R, -R), (R, -R)]
SQS = [[(x, 0), (x + R, 0), (x + R, R), (x, R)] for x in (0, R + 0.25, 2 * R + 0.5)]
BIT = [(3 * R + 0.75, 0), (3 * R + 0.75 + 0.14 * R, 0), (3 * R + 0.75 + 0.14 * R, R), (3 * R + 0.75, R)]
assert close(shoelace(OUT) - circ(R), (4 - PI) * R * R)
assert close(sum(shoelace(s) for s in SQS) + shoelace(BIT), circ(R))


@figure("s7-disc-radius-squares", size=(FULL, 1.45), panels=2, ratios=(1, 2.1), share=True, alt="(a) A circle inside a square. Dashed lines cut the square into 4 smaller squares, each as long as the radius. The 4 corners outside the circle are grey. (b) Three radius squares side by side, and a thin strip, together as big as the circle.")
def disc_radius_squares(a, b):
    kid(a)
    kid(b)
    a.polygon(OUT, fill=PALE, width=0.9)
    a.circle((0, 0), R, fill=LIGHT, width=0.9)
    a.segment((-R, 0), (R, 0), width=0.6, dash="dashed")
    a.segment((0, -R), (0, R), width=0.6, dash="dashed")
    a.text((R / 2, R), "$r$", pos="above")
    a.text((R, R / 2), "$r$", pos="right")
    a.caption = "4 radius squares"
    for s in SQS:
        b.polygon(s, fill=LIGHT, width=0.9)
        b.text(((s[0][0] + s[1][0]) / 2, R / 2), "$r \\times r$")
    b.polygon(BIT, fill=SHADE, width=0.9)
    b.text((BIT[1][0], R), "0.14 of a square", pos="above right")
    b.text((R / 2, 0), "$r$", pos="below")
    b.text((0, R / 2), "$r$", pos="left")
    b.caption = "the circle: about 3.14 radius squares"
