"""A7, Chapter 13, fig:grob-elimination. The space curve (t, t^2, t^3) and its shadow, the cusp y^3 = z^2.

A parallel projection in which t runs to the right, y to the back and z up. The shadow is drawn on a wall parallel to
the (y, z)-plane. The program checks that the shadow points satisfy y^3 = z^2.
"""

from mhb.figlib import WIDE, figure, tint

WALL = -2.1
SHOW = [-1.0, 0.0, 0.8]


def at(t, y, z):
    return (1.15 * t + 0.85 * y, 0.42 * y + 0.8 * z)


def curve(t):
    return (t, t * t, t**3)


TS = [-1 + i / 40 for i in range(81)]
for t in TS:
    _, y, z = curve(t)
    assert abs(y**3 - z**2) < 1e-12

ALT = ("A curve in space with axes t, y and z, for t from -1 to 1. To the left stands a wall parallel to the plane of y and z. "
       "On it is the shadow of the curve, a cusp with its tip at y = z = 0. Dashed lines join the points of the curve with "
       "t = -1, 0 and 0.8 to their shadows.")
COL = "accent"


@figure("a7-grob-elimination", size=(WIDE * 0.7, 2.6), alt=ALT)
def elimination(c):
    wall = [at(WALL, 0, -1.25), at(WALL, 1.3, -1.25), at(WALL, 1.3, 1.25), at(WALL, 0, 1.25)]
    c.region(wall, color="muted", k=0.85)
    c.path(wall, color="muted", width=0.4, closed=True)
    c.segment(at(WALL, 0, 0), at(WALL, 1.3, 0), color="muted", width=0.4)
    c.arrow(at(0, 0, 0), at(1.7, 0, 0), color="muted", width=0.5)
    c.arrow(at(0, 0, 0), at(0, 0.75, 0), color="muted", width=0.5)
    c.arrow(at(0, 0, -1.1), at(0, 0, 1.3), color="muted", width=0.5)
    c.label(at(1.7, 0, 0), "t", pos="right", color="muted")
    c.label(at(0, 0.75, 0), "y", pos="above", color="muted")
    c.label(at(0, 0, 1.3), "z", pos="above", color="muted")
    c.curve([at(WALL, y, z) for _, y, z in map(curve, TS)], color=tint(COL, 0.35))
    c.curve([at(*curve(t)) for t in TS], color=COL)
    for t in SHOW:
        _, y, z = curve(t)
        c.helper(at(t, y, z), at(WALL, y, z))
        c.point(at(t, y, z), color=COL)
        c.point(at(WALL, y, z), color=tint(COL, 0.35))
    c.label(at(*curve(1.0)), "(t, t^2, t^3)", pos="right", color=COL, size="footnotesize")
    c.label(at(WALL, 0.65, -1.25), "y^3 = z^2", pos="below", color=COL, size="footnotesize", gap=10)
