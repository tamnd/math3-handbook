"""T2, Chapter 5, fig:geon-opening. The ideal (7, 3 + sqrt(-5)) of Z[sqrt(-5)], a cell and two circles around 0.

The program checks that the points x + y s with x = 3y mod 7 form an ideal, that the smallest norm of a nonzero element
is 14 and belongs to 3 + s and -3 - s only, and that the disc of area 4 * 7 sqrt 5 has the radius 4.46.
"""

import math

from mhb.figlib import WIDE, figure

S = math.sqrt(5)


def member(x, y):
    return (x - 3 * y) % 7 == 0


BOX = [(x, y) for x in range(-20, 21) for y in range(-9, 10) if member(x, y)]
assert all(member(-5 * y, x) for x, y in BOX)            # closed under multiplication by s
assert member(7, 0) and member(3, 1)
NORMS = sorted((x * x + 5 * y * y, (x, y)) for x, y in BOX)
assert NORMS[:3] == [(0, (0, 0)), (14, (-3, -1)), (14, (3, 1))] and NORMS[3][0] > 14
R0 = math.sqrt(14)
R1 = math.sqrt(4 * 7 * S / math.pi)
assert 3.74 < R0 < 3.75 and 4.46 < R1 < 4.47

ALT = ("Slanted rows of dots in the plane. The shaded parallelogram has the sides 7 and 3 + sqrt(-5). A circle around 0 "
       "goes through the two dots 3 + sqrt(-5) and -3 - sqrt(-5), and no other dot except 0 lies in it. A slightly "
       "larger circle is dashed.")


@figure("t2-geon-opening", size=(WIDE, 2.9), alt=ALT)
def plot(c):
    c.region([(0, 0), (7, 0), (10, S), (3, S)], color="accent")
    c.circle((0, 0), R1, color="muted", width=0.7, dash="dashed")
    c.circle((0, 0), R0, color="ink", width=0.8)
    for x, y in BOX:
        if -8 <= x <= 12 and abs(y) <= 2:
            c.point((x, y * S), color="accent", r=2.0)
    c.arrow((0, 0), (7, 0), color="accent", width=0.8)
    c.arrow((0, 0), (3, S), color="accent", width=0.8)
    c.label((0, 0), "0", pos="below", size="footnotesize")
    c.label((7, 0), "7", pos="below", size="footnotesize")
    c.label((4.0, S), r"3 + \sqrt{-5}", pos="above right", size="footnotesize")
    c.label((-4.1, -S), r"-3 - \sqrt{-5}", pos="left", size="footnotesize")
    c.label((6.2, S / 2), r"7\sqrt5", pos="center", size="footnotesize")
