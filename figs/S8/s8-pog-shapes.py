"""S8, Chapter 5, fig:pog-shapes, fig:pog-move, fig:pog-between, fig:pog-ships and fig:pog-practice.

fig:pog-shapes: (a) the rectangle (1, 1), (5, 1), (5, 3), (1, 3) with its sides 4 and 2; (b) three corners (2, 1),
(4, 1), (4, 3) of a square and a dashed ring at the fourth corner (2, 3).
fig:pog-move: the triangle (1, 1), (3, 1), (1, 4) and its slide by 4 to the right and 1 up, with an arrow at each corner.
fig:pog-between: A(2.5, 1), B(1, 3.5), C(4.5, 2.5), and M(3, 4) halfway between (1, 4) and (5, 4).
fig:pog-ships: two grids 0 to 6: Kim's ships (3, 2, 1 points) and her shots (hits at (4, 2), (4, 3); misses).
fig:pog-practice: A(2, 5), B(5, 2), C(0, 4), D(6, 0), E(3.5, 3), F(7, 6).

Method: the sides, the slide and the halfway point are computed from the coordinates and checked.
"""
from mhb.figlib import figure, tint
from mhb.figlib.school import kid

from s8kit_pog import board, check, hit, miss, spot

RECT = [(1, 1), (5, 1), (5, 3), (1, 3)]
TRI = [(1, 1), (3, 1), (1, 4)]
SLIDE = (4, 1)


ALT_POG_SHAPES = ("Two grids, 0 to 6 across and 0 to 4 up. (a) A shaded rectangle with corners at (1, 1), (5, 1), "
                  "(5, 3) and (1, 3); its bottom side is marked 4 and its left side 2. (b) Dots at (2, 1), (4, 1) "
                  "and (4, 3), joined by solid sides. Dashed sides lead to a dashed ring with a question mark, "
                  "above (2, 1) and level with (4, 3).")


@figure("s8-pog-shapes", size=(5.3, 2.4), panels=2, alt=ALT_POG_SHAPES)
def shapes(a, b):
    kid(a)
    board(a, 6, 4)
    a.polygon(RECT, color="accent", width=1.2, fill=tint("accent", 0.85))
    for p in RECT:
        spot(a, p, r=2.0)
    check("bottom", RECT[1][0] - RECT[0][0], 4)
    check("left", RECT[3][1] - RECT[0][1], 2)
    a.label((3, 1), "4", pos="below", size="normalsize", color="accent", gap=2.0)
    a.label((1, 2), "2", pos="left", size="normalsize", color="accent", gap=2.5)
    a.caption = "a rectangle"
    kid(b)
    board(b, 6, 4)
    sq = [(2, 1), (4, 1), (4, 3)]
    side = sq[1][0] - sq[0][0]
    fourth = (sq[0][0], sq[0][1] + side)
    check("fourth", fourth, (2, 3))
    b.path(sq, color="accent", width=1.2)
    b.path([sq[2], fourth, sq[0]], color="accent", width=0.8, dash="dashed")
    for p, pos in zip(sq, ("below left", "below right", "above right")):
        spot(b, p, f"({p[0]}, {p[1]})", pos=pos, size="footnotesize", r=2.0)
    b.circle(fourth, 0.18, color="accent", width=0.9, dash="dashed", fill="white")
    b.label(fourth, "?", pos="above left", size="large", color="accent")
    b.caption = "three corners of a square"


ALT_POG_MOVE = ("A grid 0 to 8 across and 0 to 6 up. A grey triangle has corners (1, 1), (3, 1) and (1, 4). Three "
                "dashed arrows, all the same, go from its corners to the corners (5, 2), (7, 2) and (5, 5) of a "
                "purple triangle of the same shape.")


@figure("s8-pog-move", size=(4.4, 3.0), alt=ALT_POG_MOVE)
def move(c):
    kid(c)
    board(c, 8, 6)
    new = [(x + SLIDE[0], y + SLIDE[1]) for x, y in TRI]
    check("slide", new, [(5, 2), (7, 2), (5, 5)])
    c.polygon(TRI, color="ink", width=1.0, fill=tint("muted", 0.8))
    c.polygon(new, color="accent", width=1.2, fill=tint("accent", 0.8))
    for p, q in zip(TRI, new):
        c.arrow(p, q, color="accent", width=0.8, dash="dashed")
    for p, pos in zip(TRI, ("below left", "below", "left")):
        c.point(p, r=1.8)
        c.label(p, f"({p[0]}, {p[1]})", pos=pos, size="footnotesize", gap=2.2)
    for p, pos in zip(new, ("below", "below right", "above")):
        spot(c, p, f"({p[0]}, {p[1]})", pos=pos, size="footnotesize", r=1.8)


ALT_POG_BETWEEN = ("A grid 0 to 6 across and 0 to 5 up. Dot A is between 2 and 3 across, at 1 up. B is at 1 across, "
                   "between 3 and 4 up. C is between 4 and 5 across and between 2 and 3 up. Dashed lines lead from "
                   "A, B and C to the axes. A dashed line joins black dots at (1, 4) and (5, 4), with M on it at "
                   "(3, 4).")


@figure("s8-pog-between", size=(3.8, 3.0), alt=ALT_POG_BETWEEN)
def between(c):
    kid(c)
    board(c, 6, 5)
    ends = [(1, 4), (5, 4)]
    m = ((ends[0][0] + ends[1][0]) / 2, 4)
    check("halfway", m, (3.0, 4))
    c.segment(ends[0], ends[1], color="muted", width=0.8, dash="dashed")
    for p in ends:
        c.point(p, r=1.8)
    spot(c, m, "M", pos="above")
    spot(c, (2.5, 1), "A", pos="above")
    spot(c, (1, 3.5), "B", pos="right")
    spot(c, (4.5, 2.5), "C", pos="above right")
    # the halves: thin dashed guides to the number lines
    c.helper((2.5, 1), (2.5, 0))
    c.helper((4.5, 2.5), (4.5, 0))
    c.helper((4.5, 2.5), (0, 2.5))
    c.helper((1, 3.5), (0, 3.5))


SHIPS = [[(1, 5), (2, 5), (3, 5)], [(5, 1), (5, 2)], [(2, 2)]]
HITS = [(4, 2), (4, 3)]
MISSES = [(1, 1), (2, 5), (5, 5), (3, 3), (5, 2)]


ALT_POG_SHIPS = ("Two grids, 0 to 6 each way. (a) Kim's ships, shaded: a ship of 3 points at (1, 5), (2, 5), (3, "
                 "5); a ship of 1 point at (2, 2); a ship of 2 points at (5, 1) and (5, 2). (b) Kim's shots: "
                 "crosses at (4, 2) and (4, 3), and rings at (1, 1), (2, 5), (3, 3), (5, 2) and (5, 5).")


@figure("s8-pog-ships", size=(5.3, 2.6), panels=2, alt=ALT_POG_SHIPS)
def ships(a, b):
    kid(a)
    board(a, 6, 6)
    check("ship sizes", sorted(len(s) for s in SHIPS), [1, 2, 3])
    for s in SHIPS:
        x0 = min(p[0] for p in s) - 0.3
        x1 = max(p[0] for p in s) + 0.3
        y0 = min(p[1] for p in s) - 0.3
        y1 = max(p[1] for p in s) + 0.3
        a.rounded_rect(x0, y0, x1, y1, 0.28, color="ink", width=0.8, fill=tint("accent", 0.6))
        for p in s:
            a.point(p, r=1.6)
    a.caption = "Kim's ships"
    kid(b)
    board(b, 6, 6)
    for p in MISSES:
        miss(b, p)
    for p in HITS:
        hit(b, p)
    for p in ((4, 1), (4, 4)):
        check("not yet shot", p in HITS + MISSES, False)
    b.caption = "Kim's shots"


ALT_POG_PRACTICE = ("A grid 0 to 8 across and 0 to 6 up with six lettered dots. A is at 2 across, 5 up. B is at 5 "
                    "across, 2 up. C is on the up axis at 4. D is on the bottom axis at 6. E is halfway between 3 "
                    "and 4 across, at 3 up. F is at 7 across, 6 up.")


@figure("s8-pog-practice", size=(4.4, 3.0), alt=ALT_POG_PRACTICE)
def practice(c):
    kid(c)
    board(c, 8, 6)
    pts = {"A": (2, 5), "B": (5, 2), "C": (0, 4), "D": (6, 0), "E": (3.5, 3), "F": (7, 6)}
    pos = {"A": "above right", "B": "above right", "C": "right", "D": "above", "E": "above right",
           "F": "below right"}
    for name, p in pts.items():
        spot(c, p, name, pos=pos[name], size="large")
