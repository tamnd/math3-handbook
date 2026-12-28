"""G14, Chapter 1, fig:shfc-flasque. The support of a section over U and V, closed in V on the left and not on the right.

The sets are disks. The program checks that the left support stays inside U and that the right one reaches the circle
of U at points inside V.
"""

from math import cos, hypot, pi, sin

from mhb.figlib import FULL, figure

R, D = 1.5, 1.7                                       # the radius of U and V, and the distance of the centers


def disk(x, y, r, n=144):
    return [(x + r * cos(2 * pi * k / n), y + r * sin(2 * pi * k / n)) for k in range(n)]


def inside(p):                                        # push the points outside U to the circle of U
    q = hypot(*p)
    return p if q <= R else (p[0] * R / q, p[1] * R / q)


LEFT = disk(0.86, 0, 0.42)
RIGHT = [inside(p) for p in disk(1.25, 0, 0.55)]
assert max(hypot(*p) for p in LEFT) < R - 0.1
EDGE = [p for p in RIGHT if abs(hypot(*p) - R) < 1e-9]
assert len(EDGE) > 10 and all(hypot(p[0] - D, p[1]) < R for p in EDGE)

ALT = ("Two pictures of two overlapping disks U and V, with a dark set in the common part. Left: the dark set lies "
       "inside U with some distance from the circle of U. Right: the dark set is cut off by the circle of U inside V, "
       "and this part of the circle is drawn thick.")


@figure("g14-shfc-flasque", size=(FULL, 1.75), alt=ALT)
def flasque(c):
    for x, blob, right in ((0.0, LEFT, False), (6.4, RIGHT, True)):
        c.region(disk(x + D, 0, R), color="light")
        c.region([(x + p[0], p[1]) for p in blob], color="accent", k=0.4)
        c.circle((x, 0), R, color="ink", width=0.8)
        c.circle((x + D, 0), R, color="ink", width=0.8)
        if right:
            top = max(p[1] for p in EDGE)
            c.curve([(x + p[0], p[1]) for p in sorted(EDGE, key=lambda p: p[1])], color="accent", width=2.0)
            assert top < R
        c.label((x - 0.75, 0.85), "U", pos="center")
        c.label((x + D + 0.75, 0.85), "V", pos="center")
        c.label((x + (0.86 if not right else 1.08), 0), "s", pos="center")
