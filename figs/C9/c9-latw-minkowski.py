"""C9, Chapter 10, fig:latw-minkowski. Minkowski's disc for the running lattice.

The disc of area 44 = 4 det L has radius sqrt(44 / pi) = 3.742410. The program asserts that the only lattice points
in it are 0, +-(1, 3) of length sqrt(10) = 3.162278 and +-(3, -2) of length sqrt(13) = 3.605551.
"""

from math import pi, sqrt

from mhb.figlib import figure, style, tint

R = sqrt(44 / pi)
assert abs(R - 3.742410) < 1e-6
PTS = [(x, y) for x in range(-5, 6) for y in range(-5, 6) if (y - 3 * x) % 11 == 0]
IN = sorted(p for p in PTS if p[0] ** 2 + p[1] ** 2 <= R * R)
assert IN == sorted([(0, 0), (1, 3), (-1, -3), (3, -2), (-3, 2)])
assert abs(sqrt(10) - 3.162278) < 1e-6 and abs(sqrt(13) - 3.605551) < 1e-6

ALT = ("A shaded disc about the origin among the dots of the lattice. Five dots lie inside: the origin, the two "
       "accent dots (1, 3) and (-1, -3) near the edge, and the dots (3, -2) and (-3, 2), closer still to the edge.")


@figure("c9-latw-minkowski", size=(3.75, 3.45), alt=ALT)
def minkowski(c):
    c.view(-5.2, 5.2, -4.8, 4.8)
    c.segment((-5.2, 0), (5.2, 0), color="light", width=style.GRID)
    c.segment((0, -4.8), (0, 4.8), color="light", width=style.GRID)
    c.circle((0, 0), R, color="accent", width=style.CURVE, fill=tint("accent", 0.88))
    for p in PTS:
        if p not in ((1, 3), (-1, -3)):
            c.point(p, color="ink", r=1.7)
    for p, pos in (((1, 3), "above right"), ((-1, -3), "below left")):
        c.point(p, color="accent", r=2.2)
        c.label(p, f"({p[0]}, {p[1]})", pos=pos, color="accent", size="footnotesize", halo=True)
    for p, pos in (((3, -2), "below right"), ((-3, 2), "above left")):
        c.label(p, f"({p[0]}, {p[1]})", pos=pos, size="footnotesize", halo=True)
    c.label((R * 0.707, -R * 0.707), "r = 3.742", pos="below right", size="footnotesize", halo=True)
