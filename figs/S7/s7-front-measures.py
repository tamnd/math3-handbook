"""S7, front matter, fig:s7-front-measures. The three measures of the book: (a) a garden 6 units by 4 units with a
fence around it, the perimeter 6 + 4 + 6 + 4 = 20 units; (b) the same garden covered by 4 rows of 6 unit squares,
the area 24 squares; (c) a box of 2 layers of 3 rows of 4 unit cubes, the volume 24 cubes.

Method: the numbers of the captions come from the sizes L, W and the box (A, B, H), and asserts check them against
the text. The cubes are drawn by cubes(), which counts what it draws.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_front import LIGHT, SHADE, box_cells, cubes, grid, kid, rect  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

L, W = 6, 4
A, B, H = 4, 3, 2
PERIMETER = 2 * (L + W)
assert PERIMETER == 20 and L * W == 24 and A * B * H == 24


@figure("s7-front-measures", size=(FULL, 1.75), panels=3, ratios=(1, 1, 1), share=False, alt="Three measures. A garden 6 by 4 units with a fence around it of length 20 units. The same garden covered by 24 unit squares. A box filled with 24 unit cubes in 2 layers.")
def front_measures(a, b, c):
    for k in (a, b, c):
        kid(k)
    rect(a, 0, 0, L, W, fill=LIGHT, color="accent", width=2.4)
    a.label((L / 2, 0), str(L), pos="below")
    a.label((L / 2, W), str(L), pos="above")
    a.label((0, W / 2), str(W), pos="left")
    a.label((L, W / 2), str(W), pos="right")
    a.caption = f"around: perimeter {PERIMETER}"
    rect(b, 0, 0, L, W, fill=SHADE)
    grid(b, 0, 0, L, W, color="ink", width=0.5)
    b.label((L / 2, 0), str(L), pos="below")
    b.label((0, W / 2), str(W), pos="left")
    b.caption = f"cover: area {L * W}"
    n = cubes(c, box_cells(A, B, H))
    assert n == 24
    c.caption = f"fill: volume {n}"
