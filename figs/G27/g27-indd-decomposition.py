"""G27, Chapter 5, fig:indd-decomposition. The plane as the union of three zero-dimensional pieces.

The window is [0, 2] x [0, 1.5], scaled by 2. The thin lines x = k/4 and y = k/4 stand for the points with
exactly one rational coordinate, and their crossings, the dark dots, for the points with two. All other points
have none. A square with the corners (0.442 sqrt 2, 0.2785 pi) and side 0.16 pi stands for a square with
irrational corners. The program checks that each side of the square lies between 0.11 and 0.14 from the thin line
below it or to its left, in cells of side 0.25. So no dot lies on a side of the square, and the labels of the
corners, (s, t) below its corner and (s', t') above its corner, lie inside a cell and off the thin lines.
"""

import math

from mhb.figlib import FULL, figure

S = 2.0
STEP = 0.25
X0, Y0 = 0.442 * math.sqrt(2), 0.2785 * math.pi
SIDE = 0.16 * math.pi
XS = [k * STEP for k in range(9)]
YS = [k * STEP for k in range(7)]

for t in (X0, X0 + SIDE, Y0, Y0 + SIDE):
    assert 0.11 < t % STEP < 0.14
assert X0 + SIDE < 2.0 and Y0 + SIDE < 1.5

ALT = ("A grid of thin horizontal and vertical lines with dark dots at the crossings. A square drawn in the "
       "accent colour has its corners away from the lines, so its sides cross the thin lines but pass through no "
       "dot.")


@figure("g27-indd-decomposition", size=(FULL * 0.9, 2.4), panels=1, alt=ALT)
def plot(c):
    for x in XS:
        c.segment((x * S, 0.0), (x * S, 1.5 * S), color="muted", width=0.5)
    for y in YS:
        c.segment((0.0, y * S), (2.0 * S, y * S), color="muted", width=0.5)
    for x in XS:
        for y in YS:
            c.point((x * S, y * S), color="ink", r=1.4)
    sq = [(X0 * S, Y0 * S), ((X0 + SIDE) * S, Y0 * S), ((X0 + SIDE) * S, (Y0 + SIDE) * S),
          (X0 * S, (Y0 + SIDE) * S)]
    c.region(sq, color="accent", k=0.8, edge="accent", width=1.4)
    c.label(((X0 + SIDE) * S, (Y0 + SIDE) * S), r"(s', t')", pos="above", color="accent",
            size="footnotesize")
    c.label((X0 * S, Y0 * S), r"(s, t)", pos="below", color="accent", size="footnotesize")
    c.view(-0.1, 2.0 * S + 0.1, -0.1, 1.5 * S + 0.1)
