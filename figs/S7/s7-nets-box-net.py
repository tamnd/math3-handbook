"""S7, Chapter 11, fig:nets-box-net. (a) A box 6 cm long, 4 cm wide and 2 cm high, with the edges at the back
dashed. (b) A net of the box: the bottom (6 by 4) in the middle, the front and the back (6 by 2) on its long sides,
the left and the right (2 by 4) on its short sides, and the top (6 by 4) on the far side of the back. The two
faces of each pair have the same shade.

Method: the net is a list of rectangles. The asserts check that the pairs are the same size, that the net has the
area 2 x (24 + 12 + 8) = 88 of ex:nets-box-surface, and that each side face meets the bottom along an edge of the same
length (the rule of the pitfall "The edges must fit"): the left face is 2 high where it meets the front.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_nets import LIGHT, MID, SHADE, box, counts, kid, proj, solid  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

L, W, H = 6, 4, 2
NET = {"bottom": (2, 2, 8, 6), "front": (2, 0, 8, 2), "back": (2, 6, 8, 8), "top": (2, 8, 8, 12),
       "left": (0, 2, 2, 6), "right": (8, 2, 10, 6)}
FILL = {"bottom": MID, "top": MID, "front": SHADE, "back": SHADE, "left": LIGHT, "right": LIGHT}


def size(r):
    x0, y0, x1, y1 = r
    return (x1 - x0, y1 - y0)


assert size(NET["bottom"]) == size(NET["top"]) == (L, W)
assert size(NET["front"]) == size(NET["back"]) == (L, H)
assert size(NET["left"]) == size(NET["right"]) == (H, W)
assert sum(size(r)[0] * size(r)[1] for r in NET.values()) == 2 * (L * W + L * H + W * H) == 88
# the left face meets the front along x = 2: its side next to the front is 2 long, like the side of the front
assert NET["left"][2] == NET["front"][0] and size(NET["left"])[0] == size(NET["front"])[1] == H
V, F = box(L, H, W)
assert counts(V, F) == (6, 8, 12)


@figure("s7-nets-box-net", size=(FULL, 2.0), panels=2, ratios=(8.5, 12), share=True, alt="(a) A box 6 cm long, 4 cm wide and 2 cm high. (b) Its net: a 6 by 4 rectangle with 6 by 2 rectangles above and below it, 2 by 4 rectangles at its sides, and a second 6 by 4 rectangle at the top.")
def nets_box_net(a, b):
    kid(a)
    kid(b)
    # front, back, bottom, top, left, right
    solid(a, V, F, at=(0, 3), fills=[SHADE, SHADE, MID, MID, LIGHT, LIGHT])
    a.text(proj((L / 2, 0, 0), (0, 3)), "6 cm", pos="below", size="small")
    a.text(proj((0, H / 2, 0), (0, 3)), "2 cm", pos="left", size="small")
    a.text(proj((L, 0, W / 2), (0, 3)), "4 cm", pos="below right", size="small")
    a.caption = "the box"
    for name, (x0, y0, x1, y1) in NET.items():
        b.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=FILL[name], width=0.9)
        b.text(((x0 + x1) / 2, (y0 + y1) / 2), name, size="small" if x1 - x0 > 2 else "footnotesize")
    b.text((5, 0), "6 cm", pos="below", size="small")
    b.text((0, 4), "4 cm", pos="left", size="small")
    b.text((9, 2), "2 cm", pos="below", size="small")
    b.caption = "a net"
