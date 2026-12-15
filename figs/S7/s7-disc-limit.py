"""S7, Chapter 9, fig:disc-limit. Where the sides of the new shape come from. (a) A circle of radius r: its top half
of the circumference is thick and dark, the bottom half is thick and light. (b) With very many sectors, the shape is
a rectangle: the top side is the dark half of the circumference, the bottom side the light half, each 3.14 x r long,
and the height is r. So the area is 3.14 x r x r.

Method: r = 2; the rectangle is 3.14 x 2 = 6.28 long and 2 high. The asserts check that the two long sides together
are the whole circumference 2 x 3.14 x 2, and that the area of the rectangle is 3.14 x r x r.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_disc import PALE, PI, circ, close, kid, shoelace  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

R = 2.0
L = PI * R
RECT = [(0, 0), (L, 0), (L, R), (0, R)]
assert close(2 * L, 2 * PI * R) and close(shoelace(RECT), circ(R))


@figure("s7-disc-limit", size=(FULL, 1.3), panels=2, ratios=(1, 1.9), share=True, alt="(a) A circle with radius r. The top half of its edge is drawn thick and dark, the bottom half thick and light. (b) A rectangle of height r. Its top side is the dark half of the edge and its bottom side is the light half, each 3.14 times r long.")
def disc_limit(a, b):
    kid(a)
    kid(b)
    a.circle((0, 0), R, fill=PALE, color=None)
    a.arc((0, 0), R, 0, 180, width=2.2, color="accent")
    a.arc((0, 0), R, 180, 360, width=2.2, color="muted")
    a.segment((0, 0), (R, 0), width=0.8)
    a.point((0, 0), r=1.4)
    a.text((R / 2, 0), "$r$", pos="below")
    a.caption = "a circle"
    b.polygon(RECT, fill=PALE, color=None)
    b.segment((0, R), (L, R), width=2.2, color="accent")
    b.segment((0, 0), (L, 0), width=2.2, color="muted")
    b.segment((0, 0), (0, R), width=0.9)
    b.segment((L, 0), (L, R), width=0.9)
    b.text((L / 2, R), "half the circumference: $3.14 \\times r$", pos="above")
    b.text((L / 2, 0), "the other half", pos="below")
    b.text((L, R / 2), "$r$", pos="right")
    b.caption = "very many sectors"
