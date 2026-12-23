"""T5, Chapter 1, fig:labs-discs. The discs of radius 1, 1/3, 1/9 and 1/27 in the 3-adic integers.

The place of the class of a modulo 27 is computed from its three digits: each digit chooses one of three directions.
The program checks on the 27 dots that a drawn circle contains exactly the dots of its class, and that two circles are
nested or disjoint.
"""

import math

from mhb.figlib import HALF, figure, tint

R = [1.0, 0.425, 0.17]  # the radii of the circles for 1, 1/3, 1/9
STEP = [0.535, 0.225, 0.088]  # the distance of a center from the center of the larger disc


def centre(a, k):
    x = y = 0.0
    for i in range(k):
        d = a // 3 ** i % 3
        t = math.pi / 2 + 2 * math.pi * d / 3
        x, y = x + STEP[i] * math.cos(t), y + STEP[i] * math.sin(t)
    return x, y


CIRCLES = [(a, k) for k in range(3) for a in range(3 ** k)]
for a, k in CIRCLES:
    for b in range(27):
        inside = math.dist(centre(a, k), centre(b, 3)) < R[k]
        assert inside == ((a - b) % 3 ** k == 0)
for a, k in CIRCLES:
    for b, m in CIRCLES:
        if (a, k) < (b, m):
            gap = math.dist(centre(a, k), centre(b, m))
            assert gap > R[k] + R[m] or gap + min(R[k], R[m]) < max(R[k], R[m])

ALT = ("A large circle contains three circles, and each of them contains three smaller circles with three dots. The "
       "small circles have the numbers 0 to 8, so that 0, 3 and 6 are together, then 1, 4 and 7, and 2, 5 and 8.")


@figure("t5-labs-discs", size=(HALF * 1.25, 3.1), alt=ALT)
def plot(c):
    c.view(-1.05, 1.05, -1.05, 1.05)
    for a, k in CIRCLES:
        c.circle(centre(a, k), R[k], color="accent", width=(1.1, 0.9, 0.7)[k], fill=tint("accent", (0.93, 0.82, 0.68)[k]))
    for b in range(27):
        c.point(centre(b, 3), color="ink", r=1.1)
    for a in range(9):
        x, y = centre(a, 2)
        u, v = centre(a, 1)
        d = math.dist((x, y), (u, v))
        c.label((x + 0.0 * (x - u) / d, y), str(a), pos="center", size="scriptsize")
