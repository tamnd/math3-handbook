"""S7, Chapter 11, fig:nets-opening. The opening story: Lan opens a box of cereal flat. (a) The box, 14 cm wide,
20 cm high and 5 cm deep. (b) The box cut along seven of its 12 edges and opened out flat: the front with a side on
each side of it, the back next to the right side, and the top and the bottom on the front. The faces stay joined
along 5 edges.

Method: the box is drawn with the slanted view of s7_nets. The net is laid out on a grid of centimetres. The asserts
check that the net has 6 faces whose areas add up to the surface area 2 x (14 x 20 + 14 x 5 + 5 x 20) = 900, that it
has 5 joins, so 12 - 5 = 7 edges are cut, and that every join is between two faces with the same edge length.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_nets import LIGHT, MID, SHADE, box, kid, proj, solid  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

L, H, W = 14, 20, 5
# the net: name -> (x0, y0, x1, y1)
NET = {
    "front": (5, 5, 19, 25),
    "left": (0, 5, 5, 25),
    "right": (19, 5, 24, 25),
    "back": (24, 5, 38, 25),
    "top": (5, 25, 19, 30),
    "bottom": (5, 0, 19, 5),
}
FILL = {"front": SHADE, "back": SHADE, "left": LIGHT, "right": LIGHT, "top": MID, "bottom": MID}


def joins(net):
    """Pairs of faces that share a whole edge in the net."""
    out = []
    names = list(net)
    for i, p in enumerate(names):
        for q in names[i + 1:]:
            a, b = net[p], net[q]
            if (a[2] == b[0] or b[2] == a[0]) and a[1] == b[1] and a[3] == b[3]:
                out.append((p, q))
            if (a[3] == b[1] or b[3] == a[1]) and a[0] == b[0] and a[2] == b[2]:
                out.append((p, q))
    return out


area = sum((x1 - x0) * (y1 - y0) for x0, y0, x1, y1 in NET.values())
assert area == 2 * (L * H + L * W + W * H) == 900
assert len(NET) == 6 and len(joins(NET)) == 5 and 12 - len(joins(NET)) == 7


@figure("s7-nets-opening", size=(FULL, 2.0), panels=2, ratios=(19, 38), share=True, alt="(a) A tall box of cereal drawn in a slanted view. (b) The same box opened out flat: four tall rectangles in a row, the front, the right side, the back and the left side, with a short rectangle above and below the front.")
def nets_opening(a, b):
    kid(a)
    kid(b)
    v, f = box(L, H, W)
    solid(a, v, f, fills=[SHADE, SHADE, MID, MID, LIGHT, LIGHT], hidden=False)
    for k in range(3):
        y = 6 + 4 * k
        a.path([proj((2, y, 0)), proj((12, y + 1, 0))], width=1.4, color="white")
    a.text(proj((L / 2, -0.5, 0)), "14 cm", pos="below")
    a.text(proj((-0.3, H / 2, 0)), "20 cm", pos="left")
    a.text(proj((L, 0, W / 2)), "5 cm", pos="below right")
    a.caption = "a box of cereal"
    for name, (x0, y0, x1, y1) in NET.items():
        b.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=FILL[name], width=0.9)
        b.text(((x0 + x1) / 2, (y0 + y1) / 2), name, size="normalsize" if x1 - x0 > 6 else "footnotesize")
    b.caption = "the box opened out"
