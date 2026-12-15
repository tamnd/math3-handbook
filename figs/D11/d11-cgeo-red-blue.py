"""D11, Chapter 10, fig:cgeo-red-blue. A line through a red and a blue point that splits both colours equally.

Red points are filled dots and blue points are hollow dots, four of each. Left: p is the lowest point, here red. The
other seven points are numbered by the angle of the ray from p, from right to left. The line from p to point 5 has
two red and two blue points on its right and one of each on its left. Right: the walk that goes up one step at a red
point and down one step at a blue point, in the order of the numbers. It ends at -1, and it first reaches -1 at point
5, which is blue. The method: the program sorts the points by angle about p, builds the walk, finds the first step
to -1, and checks the counts of each colour on both sides of the line.
"""

import math

from mhb.figlib import FULL, figure

PTS = [(0.0, 0.0), (2.2, 0.5), (2.6, 2.4), (1.6, 1.7), (0.7, 2.2), (-0.4, 1.5), (-1.3, 2.3), (-2.0, 0.6)]
COL = ["r", "r", "r", "b", "b", "b", "r", "b"]
assert COL.count("r") == 4 and COL.count("b") == 4
P = PTS[0]
assert all(q[1] > P[1] for q in PTS[1:])
ORDER = sorted(range(1, 8), key=lambda i: math.atan2(PTS[i][1] - P[1], PTS[i][0] - P[0]))
assert ORDER == list(range(1, 8))
WALK = [0]
for i in ORDER:
    WALK.append(WALK[-1] + (1 if COL[i] == "r" else -1))
assert WALK[-1] == -1
HIT = WALK.index(-1)
Q = ORDER[HIT - 1]
assert Q == 5 and COL[Q] == "b"


def side(i):
    a, b = PTS[Q], PTS[i]
    return (a[0] - P[0]) * (b[1] - P[1]) - (a[1] - P[1]) * (b[0] - P[0])


RIGHT = [COL[i] for i in range(1, 8) if i != Q and side(i) < 0]
LEFT = [COL[i] for i in range(1, 8) if i != Q and side(i) > 0]
assert RIGHT.count("r") == RIGHT.count("b") == 2 and LEFT.count("r") == LEFT.count("b") == 1

ALT = ("Left: eight dots, four filled and four hollow. The lowest dot p is filled; the other seven carry the numbers 1 "
       "to 7 from right to left. A line runs from p through the hollow dot 5. Right: a walk of seven steps up and down "
       "on a grid, with heights 0, 1, 2, 1, 0, -1, 0, -1; a horizontal dashed line marks height -1, and the walk "
       "first touches it at step 5.")


@figure("d11-cgeo-red-blue", size=(FULL, 2.3), panels=2, alt=ALT)
def red_blue(left, right):
    a, b = P, PTS[Q]
    u = (b[0] - a[0], b[1] - a[1])
    left.segment((a[0] - 0.4 * u[0], a[1] - 0.4 * u[1]), (a[0] + 1.6 * u[0], a[1] + 1.6 * u[1]),
                 color="accent", width=1.1)
    for i, p in enumerate(PTS):
        left.point(p, r=2.3, hollow=COL[i] == "b")
        left.label(p, "p" if i == 0 else str(i), pos="right", size="footnotesize")
    right.grid(0, 7, -2, 3, step=1.0, color="light")
    right.segment((0, -1), (7, -1), color="muted", width=0.7, dash="dashed")
    right.path([(i, w) for i, w in enumerate(WALK)], width=1.1)
    for i, w in enumerate(WALK):
        right.point((i, w), r=1.6, color="accent" if i == HIT else "ink")
    for i in range(8):
        right.label((i, -2), str(i), pos="below", size="footnotesize")
    right.label((0, 0), "0", pos="left", size="footnotesize")
    right.label((0, -1), "-1", pos="left", size="footnotesize")
