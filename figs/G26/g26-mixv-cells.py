"""G26, Chapter 6, fig:mixv-cells. The sum of T = conv{0, (2, 0), (0, 1)} and -T, with its mixed subdivision.

The program checks that T + (-T) is the hexagon of area 6, that the four pieces T, -T, [-2, 0] x [0, 1] and
[0, 2] x [-1, 0] have the areas 1, 1, 2, 2, and that V(T, -T) = (6 - 1 - 1)/2 = 2.
"""

from mhb.figlib import HALF, figure

T = [(0, 0), (2, 0), (0, 1)]
MT = [(0, 0), (-2, 0), (0, -1)]
HEX = [(2, 0), (0, 1), (-2, 1), (-2, 0), (0, -1), (2, -1)]
C1 = [(-2, 0), (0, 0), (0, 1), (-2, 1)]
C2 = [(0, -1), (2, -1), (2, 0), (0, 0)]


def area(pts):
    return abs(0.5 * sum(p[0] * q[1] - q[0] * p[1] for p, q in zip(pts, pts[1:] + pts[:1])))


sums = {(p[0] + q[0], p[1] + q[1]) for p in T for q in MT}
assert set(HEX) <= sums
assert area(HEX) == 6 and area(T) == 1 and area(MT) == 1 and area(C1) == 2 and area(C2) == 2
assert (area(HEX) - area(T) - area(MT)) / 2 == 2

ALT = ("A hexagon around the origin, cut into four pieces: the triangle T in the upper right, its reflection -T in the "
       "lower left, a rectangle of width two and height one in the upper left, and a rectangle of the same size in "
       "the lower right. The two rectangles are shaded as mixed cells.")


@figure("g26-mixv-cells", size=(HALF, 1.9), alt=ALT)
def cellsfig(a):
    a.view(-2.5, 2.5, -1.4, 1.4)
    a.region(C1, color="accent", k=0.5, edge="accent")
    a.region(C2, color="accent", k=0.5, edge="accent")
    a.region(T, color="light", k=1.0, edge="ink")
    a.region(MT, color="light", k=1.0, edge="ink")
    a.polygon(HEX, color="ink", width=1.0)
    a.label((0.55, 0.3), "T", pos="center")
    a.label((-0.6, -0.3), "-T", pos="center")
    a.point((0, 0), "0", pos="below right", size="footnotesize")
