"""S7, Chapter 11, fig:nets-pyramid-net. (a) A square pyramid with a bottom of 6 cm by 6 cm; each triangle has a
height of 5 cm from the middle of its bottom edge to the top. (b) Its net: the square with a triangle on each side,
like a star. (c) The same square with triangles only 2 cm high, which do not fold into a pyramid.

Method: the top of the pyramid is 4 above the middle of the bottom, because 3 x 3 + 4 x 4 = 5 x 5. The asserts
check that the slanted height of the solid is 5, the counts of the pyramid (5, 5, 8), the area 36 + 4 x 15 = 96 of
ex:nets-pyramid, and that a triangle 2 high is shorter than half the side, 3, so its tip cannot reach the top.
"""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_nets import LIGHT, MID, SHADE, counts, kid, proj, pyramid, solid  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

S, T, SHORT = 6, 5, 2
V, F = pyramid([(0, 0), (S, 0), (S, S), (0, S)], (S / 2, 4, S / 2))
assert counts(V, F) == (5, 5, 8)
assert math.isclose(math.dist(V[4], (S / 2, 0, 0)), T)
assert S * S + 4 * (S * T / 2) == 96
assert SHORT < S / 2 < T


def star(c, h):
    c.polygon([(0, 0), (S, 0), (S, S), (0, S)], fill=MID, width=0.9)
    m = S / 2
    for tri in ([(0, 0), (S, 0), (m, -h)], [(S, 0), (S, S), (S + h, m)], [(S, S), (0, S), (m, S + h)], [(0, S), (0, 0), (-h, m)]):
        c.polygon(tri, fill=LIGHT, width=0.9)


@figure("s7-nets-pyramid-net", size=(FULL, 2.0), panels=3, ratios=(8.6, 16, 10), share=True, alt="(a) A square pyramid. (b) Its net: a square with a triangle on each side, like a star. (c) A square with four short triangles, which does not fold into a pyramid.")
def nets_pyramid_net(a, b, c):
    for p in (a, b, c):
        kid(p)
    solid(a, V, F, at=(0, 5), fills=[MID, SHADE, LIGHT, LIGHT, LIGHT])
    a.text(proj((S / 2, 0, 0), (0, 5)), "6 cm", pos="below", size="small")
    a.caption = "the pyramid"
    star(b, T)
    b.segment((S / 2, S), (S / 2, S + T), width=0.5, dash="dashed")
    # low on the dashed height and smaller, so that the words fit inside the triangle
    b.text((S / 2 + 0.05, S + 0.1 * T), "5 cm", pos="right", size="scriptsize")
    b.text((S / 2, 0), "6 cm", pos="above", size="small")
    b.caption = "a net"
    star(c, SHORT)
    c.text((S / 2, S / 2), "too short", size="small")
    c.caption = "not a net"
