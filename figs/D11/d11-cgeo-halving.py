"""D11, Chapter 10, fig:cgeo-halving. The two facts behind the windmill, for seven points.

Left: seven points and, through each point, the line with one fixed direction (the arrow). Each line carries the
number of points on its left. The numbers are 0, 1, ..., 6, so exactly one line has k = 3 points on its left. Right:
a line through the point Q turns clockwise. Three of its positions are drawn, with 1, 2 and 3 points on the left: the
count changes by one each time the line passes another point. The method: the program checks that the seven counts
on the left are 0 to 6, and finds by a fine sweep of the direction about Q that the count goes up or down by exactly
one at each step and reaches 3.
"""

import math

from mhb.figlib import FULL, figure

PTS = [(0.0, 0.0), (1.3, 0.9), (0.6, 1.9), (-1.1, 1.3), (-1.7, -0.4), (-0.4, -1.5), (1.4, -1.1)]
U = (math.cos(math.radians(70)), math.sin(math.radians(70)))


def left_of(o, u, pts):
    return sum(1 for a in pts if a != o and u[0] * (a[1] - o[1]) - u[1] * (a[0] - o[0]) > 1e-9)


COUNTS = [left_of(p, U, PTS) for p in PTS]
assert sorted(COUNTS) == list(range(7))

Q = PTS[4]
STEPS = []
for t in range(3600):
    a = math.radians(70 - t / 10)
    STEPS.append((a, left_of(Q, (math.cos(a), math.sin(a)), PTS)))
for (a, x), (b, y) in zip(STEPS, STEPS[1:]):
    assert abs(x - y) <= 1


def first(count):
    # the middle of the first run of directions with this count after the start
    run = [a for a, x in STEPS if x == count]
    i = 0
    while i + 1 < len(run) and abs(run[i + 1] - run[i]) < 0.002:
        i += 1
    return (run[0] + run[i]) / 2


assert STEPS[0][1] == 1
DIRS = [first(1), first(2), first(3)]
assert DIRS[0] > DIRS[1] > DIRS[2]

ALT = ("Left: seven dots, each with a short arrow through it in one common direction, and a number from 0 to 6 next "
       "to each dot; the arrow with 3 is drawn in a second colour. Right: the same dots. Three arrows pass "
       "through the dot Q in three directions, turning clockwise, with the numbers 1, 2 and 3 at their heads.")


def ray(c, o, u, t, color, width, text, at_head=True):
    c.arrow((o[0] - t * u[0], o[1] - t * u[1]), (o[0] + t * u[0], o[1] + t * u[1]), color=color, width=width)
    if at_head:
        c.label((o[0] + t * u[0], o[1] + t * u[1]), text, pos="above", size="footnotesize")
    else:
        c.label(o, text, pos="right", size="footnotesize")


@figure("d11-cgeo-halving", size=(FULL, 2.6), panels=2, alt=ALT)
def halving(left, right):
    for p, k in zip(PTS, COUNTS):
        ray(left, p, U, 0.6, "accent" if k == 3 else "muted", 1.2 if k == 3 else 0.6, str(k), at_head=False)
    for p in PTS:
        left.point(p, r=2.0)
    for a, k in zip(DIRS, (1, 2, 3)):
        u = (math.cos(a), math.sin(a))
        ray(right, Q, u, 2.0, "accent" if k == 3 else "muted", 1.2 if k == 3 else 0.6, str(k))
    for p in PTS:
        right.point(p, r=2.0)
    right.label(Q, "Q", pos="below right")
