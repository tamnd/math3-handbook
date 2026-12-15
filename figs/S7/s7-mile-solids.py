"""S7, back matter, fig:s7-mile-solids. Questions 13 and 14 of the milestone check. (a) A box 5 cm long, 4 cm wide
and 3 cm high: volume 60 cubic centimetres, surface area 2 x (20 + 15 + 12) = 94 square centimetres. (b) Three
patterns of six squares, A, B and C. A (a cross) and B (a row of four with one square above the first and one
below the last) fold into a cube; C (two rows of three) does not.

Method: the box is drawn with a slanted view (depth at 35 degrees, half length). For the nets, a small program
rolls a cube over each pattern and records which face lands on each square; an assert checks that A and B give six
different faces and that C gives a face twice.
"""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_mile import LIGHT, SHADE, dim, kid  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

L, W, H = 5, 4, 3
assert L * W * H == 60 and 2 * (L * W + L * H + W * H) == 94
DX, DY = 0.5 * W * math.cos(math.radians(35)), 0.5 * W * math.sin(math.radians(35))

NETS = {
    "A": [(1, 0), (0, 1), (1, 1), (2, 1), (1, 2), (1, 3)],
    "B": [(0, 2), (0, 1), (1, 1), (2, 1), (3, 1), (3, 0)],
    "C": [(0, 0), (1, 0), (2, 0), (0, 1), (1, 1), (2, 1)],
}


def faces(cells):
    """Roll a cube from the first square over the pattern; return the face (as a direction) under each square."""
    start = cells[0]
    # the cube is a frame: down, north, east as vectors; rolling east sends down -> east, east -> up, and so on
    seen = {start: (0, 0, -1)}
    stack = [(start, ((0, 0, -1), (0, 1, 0), (1, 0, 0)))]
    while stack:
        (x, y), (d, n, e) = stack.pop()
        neg = lambda v: tuple(-t for t in v)  # noqa: E731
        moves = {(1, 0): (e, n, neg(d)), (-1, 0): (neg(e), n, d), (0, 1): (n, neg(d), e), (0, -1): (neg(n), d, e)}
        for (mx, my), frame in moves.items():
            q = (x + mx, y + my)
            if q in cells and q not in seen:
                seen[q] = frame[0]
                stack.append((q, frame))
    return seen


for k, cells in NETS.items():
    got = faces(cells)
    assert len(got) == 6
    assert (len(set(got.values())) == 6) == (k != "C"), k


@figure("s7-mile-solids", size=(FULL, 1.7), panels=2, ratios=(1, 1.8), share=False, alt="A box 5 cm long, 4 cm wide and 3 cm high. Three patterns of six squares: A is a cross, B is a row of four with one square above the first and one below the last, and C is two rows of three.")
def mile_solids(a, b):
    kid(a)
    kid(b)
    front = [(0, 0), (L, 0), (L, H), (0, H)]
    top = [(0, H), (L, H), (L + DX, H + DY), (DX, H + DY)]
    side = [(L, 0), (L + DX, DY), (L + DX, H + DY), (L, H)]
    a.polygon(front, fill=LIGHT, width=0.9)
    a.polygon(top, fill=SHADE, width=0.9)
    a.polygon(side, fill=LIGHT, width=0.9)
    dim(a, (0, 0), (L, 0), "5 cm", "below")
    dim(a, (0, 0), (0, H), "3 cm", "left")
    dim(a, (L, 0), (L + DX, DY), "4 cm", "below right")
    a.caption = "a box"
    for k, (name, cells) in enumerate(NETS.items()):
        x0 = 5.2 * k
        for i, j in cells:
            b.polygon([(x0 + i, j), (x0 + i + 1, j), (x0 + i + 1, j + 1), (x0 + i, j + 1)], fill=LIGHT, width=0.8)
        b.text((x0 + 2, -0.6), name, size="normalsize")
    b.caption = "three patterns"
