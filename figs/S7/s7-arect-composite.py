"""S7, Chapter 6, fig:arect-composite. Three ways to find the area of the same L shape (lengths in metres: bottom 9,
left 7, top 4, lower right 3). (a) Cut across: 9 x 3 + 4 x 4 = 27 + 16 = 43. (b) Cut up and down: 4 x 7 + 5 x 3 =
28 + 15 = 43. (c) Take the corner (dashed) away from the big rectangle: 9 x 7 - 5 x 4 = 63 - 20 = 43.

Method: the parts are rect() pieces; the asserts check with the shoelace area of the L that each way gives 43.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_arect import LIGHT, SHADE, area, dim, kid, mid, rect  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

L = [(0, 0), (9, 0), (9, 3), (4, 3), (4, 7), (0, 7)]
WAYS = [[rect(0, 0, 9, 3), rect(0, 3, 4, 4)], [rect(0, 0, 4, 7), rect(4, 0, 5, 3)]]
CORNER = rect(4, 3, 5, 4)
assert area(L) == 43
assert all(sum(area(p) for p in w) == 43 for w in WAYS)
assert area(rect(0, 0, 9, 7)) - area(CORNER) == 43


def outline(c):
    dim(c, (0, 0), (9, 0), "9 m", "below")
    dim(c, (0, 0), (0, 7), "7 m", "left")
    dim(c, (0, 7), (4, 7), "4 m", "above")
    dim(c, (9, 0), (9, 3), "3 m", "right")


@figure("s7-arect-composite", size=(FULL, 1.75), panels=3, share=True, alt="The same L shape three times. (a) A cut across makes a rectangle 9 m by 3 m and a rectangle 4 m by 4 m. (b) A cut up and down makes a rectangle 4 m by 7 m and a rectangle 5 m by 3 m. (c) The L is a rectangle 9 m by 7 m with a corner 5 m by 4 m taken away; the corner is drawn dashed.")
def arect_composite(a, b, c):
    for k in (a, b, c):
        kid(k)
    for k, way, texts in ((a, WAYS[0], ("27 m²", "16 m²")), (b, WAYS[1], ("28 m²", "15 m²"))):
        for part, fill, t in zip(way, (LIGHT, SHADE), texts):
            k.polygon(part, fill=fill, width=0.6)
            k.text(mid(part), t)
        k.polygon(L, fill=None, width=0.9)
        outline(k)
    a.caption = "27 + 16 = 43"
    b.caption = "28 + 15 = 43"
    c.polygon(L, fill=LIGHT, width=0.9)
    c.polygon(CORNER, fill=None, width=0.7, dash="dashed")
    c.text(mid(CORNER), "20 m²")
    dim(c, (4, 7), (9, 7), "5 m", "above")
    outline(c)
    c.caption = "63 - 20 = 43"
