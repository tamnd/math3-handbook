"""S7, Chapter 5, fig:perim-edges. A rectangle of 4 by 3 squares on square paper with sides of 1 cm. (a) Count the
edges all around it, 1 to 14: the perimeter is 14 cm. (b) Ben counts the squares along the border instead and
gets 10, which is wrong: a corner square has two edges on the border.

Method: the border edges come from boundary() and the border squares are the cells next to the outside; asserts
check 14 and 10.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_perim import LIGHT, SHADE, boundary, cells_of, fill_cells, kid, outline_cells  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

W, H = 4, 3
CELLS = cells_of(0, 0, W, H)
EDGES = boundary(CELLS)
BORDER = [(x, y) for x, y in CELLS if x in (0, W - 1) or y in (0, H - 1)]
assert len(EDGES) == 2 * (W + H) == 14 and len(BORDER) == 10


def around(edges):
    """The edges in the order of a walk counterclockwise from (0, 0)."""
    def key(e):
        (x0, y0), (x1, y1) = e
        if y0 == y1 == 0:
            return (0, x0)
        if x0 == x1 == W:
            return (1, y0)
        if y0 == y1 == H:
            return (2, -x0)
        return (3, -y0)
    return sorted(edges, key=key)


@figure("s7-perim-edges", size=(FULL, 1.6), panels=2, alt="A rectangle of 4 by 3 squares. On the left the 14 edges around it are numbered. On the right the 10 squares along the border are numbered, which is a wrong way to find the perimeter.")
def edges_fig(a, b):
    for c in (a, b):
        kid(c, "normalsize")
        fill_cells(c, CELLS, fill="white")
    for k, ((x0, y0), (x1, y1)) in enumerate(around(EDGES), start=1):
        m = ((x0 + x1) / 2, (y0 + y1) / 2)
        out = {(0,): 270}.get(())
        if y0 == y1:
            out = 270 if y0 == 0 else 90
        else:
            out = 0 if x0 == W else 180
        a.label(m, str(k), pos=out, size="small", math=False, gap=3)
    outline_cells(a, CELLS, color="accent")
    a.caption = "count the edges: 14 cm"
    fill_cells(b, BORDER, fill=LIGHT)
    order = sorted(BORDER, key=lambda p: (0, p[0]) if p[1] == 0 else ((1, p[1]) if p[0] == W - 1 else
                                         ((2, -p[0]) if p[1] == H - 1 else (3, -p[1]))))
    for k, (x, y) in enumerate(order, start=1):
        b.text((x + 0.5, y + 0.5), str(k), size="small")
    outline_cells(b, CELLS, color="ink", width=1.0)
    b.caption = "Ben counts squares: 10 is wrong"
