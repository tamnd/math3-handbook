"""A3, Chapter 4, fig:act-grid-orbits. The quarter turns about the origin acting on the points of a grid.

The group of the four rotations by multiples of 90 degrees acts on the 25 points (x, y) with |x|, |y| <= 2, by
(x, y) -> (-y, x). The program finds the orbits: the origin alone, and six orbits of four points, each the corners
of a square centred at the origin. 1 + 6 · 4 = 25.
"""

from mhb.figlib import WIDE, figure

PTS = [(x, y) for x in range(-2, 3) for y in range(-2, 3)]


def turn(p):
    return (-p[1], p[0])


ORBITS = []
seen = set()
for p in PTS:
    if p in seen:
        continue
    o = [p]
    while turn(o[-1]) != p:
        o.append(turn(o[-1]))
    seen.update(o)
    ORBITS.append(o)
assert sorted(len(o) for o in ORBITS) == [1, 4, 4, 4, 4, 4, 4]
COLS = ["series1", "series2", "series3", "series4", "series5", "ink"]

ALT = ("A five by five grid of points round the origin. The origin, drawn hollow, is a single point. The other 24 points fall into "
       "six groups of four, each group in its own colour: the four points of a group are carried to each other by "
       "quarter turns. One group, the points (2, 1), (-1, 2), (-2, -1) and (1, -2), is joined by a dashed square.")


@figure("a3-act-grid-orbits", size=(WIDE * 0.62, 2.5), alt=ALT)
def grid(c):
    k = 0
    for o in ORBITS:
        if len(o) == 1:
            c.point(o[0], color="muted", r=2.6, hollow=True)
            continue
        col = COLS[k]
        k += 1
        if (2, 1) in o:
            c.path(o, closed=True, color=col, width=0.6, dash="dashed")
        for p in o:
            c.point(p, color=col, r=2.6)
    c.arc((0, 0), 0.55, 15, 75, color="muted", width=0.7, arrow="->")
