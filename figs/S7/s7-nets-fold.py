"""S7, Chapter 11, fig:nets-fold. (a) A net of a cube in the shape of a cross: a column of four squares with one
square on each side of the second square from the top. Each square has the name of the face that it makes: bottom
in the middle, then left, right, back and front round it, and the top at the end of the column. (b) The folded cube,
with the top, the front and the right in view.

Method: rolls() of s7_nets rolls a cube over the net from the bottom square and says which face lies on each square.
The asserts check that the names in the picture are the faces that the rolling gives, that all six are different,
and the counts in the text: 5 joins inside the net, 14 edges round its outside, 14 / 2 + 5 = 12 edges of the cube.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_nets import LIGHT, MID, SHADE, box, kid, proj, rolls, solid, square  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

DIRS = {(0, 0, -1): "bottom", (0, 0, 1): "top", (1, 0, 0): "right", (-1, 0, 0): "left", (0, 1, 0): "back", (0, -1, 0): "front"}
NET = {(1, 2): "bottom", (0, 2): "left", (2, 2): "right", (1, 3): "back", (1, 1): "front", (1, 0): "top"}
FILL = {"bottom": MID, "top": MID, "left": LIGHT, "right": LIGHT, "front": SHADE, "back": SHADE}

got = rolls(list(NET))
assert {p: DIRS[d] for p, d in got.items()} == NET and len(set(NET.values())) == 6
inner = sum(1 for (x, y) in NET for d in ((1, 0), (0, 1)) if (x + d[0], y + d[1]) in NET)
assert inner == 5 and 4 * 6 - 2 * inner == 14 and 14 // 2 + inner == 12


@figure("s7-nets-fold", size=(WIDE, 1.9), panels=2, ratios=(3.2, 3.2), share=False, alt="(a) A cross of six squares with the words back, left, bottom, right, front and top. (b) A cube with the words top, front and right on the faces that you can see.")
def nets_fold(a, b):
    kid(a)
    kid(b)
    for (x, y), name in NET.items():
        square(a, x, y, fill=FILL[name], text=name, size="footnotesize")
    a.caption = "the net"
    v, f = box(2, 2, 2)
    solid(b, v, f, fills=[SHADE, SHADE, MID, MID, LIGHT, LIGHT])
    b.text(proj((1, 2, 1)), "top", size="small")
    b.text(proj((1.2, 1, 0)), "front", size="small")
    b.text(proj((2, 1, 1)), "right", size="small")
    b.caption = "the cube"
