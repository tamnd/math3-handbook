"""G13, Chapter 8, fig:qcoh-opening. How many generators the ideal (x, y) needs near the points of the plane over F_7.

The ideal has two generators and the relation (y, -x). So the number at a point is 2 minus the rank of the row (y, -x) there.
"""

from mhb.figlib import WIDE, figure, tint

P = 7
RANGE = range(-3, 4)


def generators(x, y):
    return 2 - int(y % P != 0 or -x % P != 0)


VALUES = {(x, y): generators(x, y) for x in RANGE for y in RANGE}
assert len(VALUES) == P * P and [p for p, v in VALUES.items() if v == 2] == [(0, 0)]
assert sum(v == 1 for v in VALUES.values()) == P * P - 1

ALT = ("A square grid of 7 by 7 numbers with the coordinates from -3 to 3 below and at the left. The number at the origin is 2, "
       "in a dark circle. All other 48 numbers are 1.")


@figure("g13-qcoh-opening", size=(WIDE, 2.75), alt=ALT)
def opening(c):
    sx, sy = 1.25, 0.8
    for k in RANGE:
        c.segment((-3 * sx, k * sy), (3 * sx, k * sy), color="light", width=0.5, layer=0)
        c.segment((k * sx, -3 * sy), (k * sx, 3 * sy), color="light", width=0.5, layer=0)
        c.label((k * sx, -3.75 * sy), str(k), pos="center", size="footnotesize", color="muted")
        c.label((-3.65 * sx, k * sy), str(k), pos="center", size="footnotesize", color="muted")
    for (x, y), v in VALUES.items():
        big = v == 2
        c.circle((x * sx, y * sy), 0.32 if big else 0.2, color="accent" if big else None, width=1.2,
                 fill=tint("accent", 0.7) if big else "white", layer=1)
        c.label((x * sx, y * sy), str(v), pos="center", size="small" if big else "footnotesize")
    c.label((3.75 * sx, -3.75 * sy), "x", pos="center", size="footnotesize")
    c.label((-3.65 * sx, 3.8 * sy), "y", pos="center", size="footnotesize")
