"""S8, Chapter 5, fig:pog-opening, fig:pog-across, fig:pog-swap and fig:pog-edges.

fig:pog-opening: Kim's map of the school garden on a grid 0 to 7 across and 0 to 6 up: the gate at the origin, the
fence along the bottom, the path 4 across and 3 up to the box under the apple tree at (4, 3), the pond at (1, 5) and
the bench at (6, 2).
fig:pog-across: the point (3, 2) with the arrows 3 across and 2 up.
fig:pog-swap: (1, 4) and (4, 1), each with its route, in two colours.
fig:pog-edges: (4, 0), (0, 3) and the origin (0, 0).

Method: the places are data; the routes are drawn from the coordinates, so each arrow ends on its point.
"""
from mhb.figlib import figure
from mhb.figlib.school import kid

from s8kit_pog import bench, board, box, check, gate, pond, route, spot, tree

PLACES = {"treasure": (4, 3), "pond": (1, 5), "bench": (6, 2)}
check("treasure", PLACES["treasure"], (4, 3))


ALT_POG_OPENING = ("A grid 0 to 7 across and 0 to 6 up. The gate is at 0, and the fence runs along the bottom. A "
                   "path goes 4 across along the fence, then 3 up, to the treasure box under an apple tree. A pond "
                   "is at 1 across, 5 up, and a bench at 6 across, 2 up.")


@figure("s8-pog-opening", size=(4.6, 3.4), alt=ALT_POG_OPENING)
def opening(c):
    kid(c)
    board(c, 7, 6)
    gate(c, (0.0, 0.0), w=0.5)
    c.text((-0.3, -0.75), "gate", size="footnotesize")
    c.text((6.4, 0.3), "fence", size="footnotesize", color="muted")
    route(c, PLACES["treasure"], labels=True)
    tree(c, (4.25, 3.05), s=1.15)
    box(c, (4.0, 3.0), s=0.4)
    pond(c, (1.0, 5.0))
    c.point(PLACES["pond"], r=1.6)
    bench(c, (6.0, 2.1), w=0.8)
    c.point(PLACES["bench"], r=1.6)
    c.text((1.0, 5.55), "pond", size="footnotesize")
    c.text((6.0, 2.65), "bench", size="footnotesize")
    c.text((3.7, 2.75), "treasure", pos="left", size="footnotesize")


ALT_POG_ACROSS = ("A grid 0 to 5 across and 0 to 4 up, with 0 at the corner labelled origin. An arrow marked 3 "
                  "across runs along the bottom from 0 to 3, and an arrow marked 2 up goes from there to a dot "
                  "labelled (3, 2).")


@figure("s8-pog-across", size=(3.6, 2.7), alt=ALT_POG_ACROSS)
def across(c):
    kid(c)
    board(c, 5, 4)
    route(c, (3, 2))
    spot(c, (3, 2), "(3, 2)", pos="above right", size="large")
    c.text((0, -0.15), "origin", pos="below right", size="footnotesize", gap=9)  # below the tick numbers


ALT_POG_SWAP = ("A grid 0 to 5 across and 0 to 5 up. A purple route goes 1 across, then 4 up, to the point (1, 4). "
                "A grey route goes 4 across, then 1 up, to the point (4, 1).")


@figure("s8-pog-swap", size=(3.6, 3.0), alt=ALT_POG_SWAP)
def swap(c):
    kid(c)
    board(c, 5, 5)
    route(c, (4, 1), labels=False, color="muted")
    spot(c, (4, 1), "(4, 1)", pos="above right", size="large", color="ink")
    route(c, (1, 4), labels=False, color="accent")
    spot(c, (1, 4), "(1, 4)", pos="above right", size="large")


ALT_POG_EDGES = ("A grid 0 to 5 across and 0 to 4 up, with three dots. (0, 0) is at the corner, (4, 0) is on the "
                 "bottom line at 4, and (0, 3) is on the left line at 3.")


@figure("s8-pog-edges", size=(3.6, 2.7), alt=ALT_POG_EDGES)
def edges(c):
    kid(c)
    board(c, 5, 4)
    spot(c, (4, 0), "(4, 0)", pos="above", size="large")
    spot(c, (0, 3), "(0, 3)", pos="right", size="large")
    spot(c, (0, 0), "(0, 0)", pos="above right", size="large")
