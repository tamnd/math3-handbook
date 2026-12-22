"""A10, Chapter 4, fig:drvf-opening. The sign action on 0 -> Z -> Z -> Z/2 -> 0.

Rows from the top: Z with n at the place 2n, Z with n at the place n, and Z/2. So the map 2 is vertical. Arcs join n
and -n. Colored points are fixed by the sign. The program checks the fixed points and that no odd integer is one.
"""

from math import cos, pi, sin

from mhb.figlib import FULL, figure

top = range(-2, 3)
mid = range(-5, 6)
assert [n for n in top if -n == n] == [0] and [n for n in mid if -n == n] == [0]
assert [c for c in (0, 1) if (-c) % 2 == c] == [0, 1]             # both classes are fixed
assert all(-n != n for n in mid if n % 2 == 1)                    # no lift of the class 1 is fixed

ALT = ("Three rows. Top: the integers from minus 2 to 2, wide apart. Middle: the integers from minus 5 to 5. Bottom: "
       "the two classes 0 and 1. Arcs join each integer and its negative. Arrows lead from the top row down to the "
       "even integers, from 0 to the class 0, and from 1 and minus 1 to the class 1. The points 0 in the upper rows "
       "and both classes are colored.")

U = 0.62
Y = [2.75, 1.3, 0.0]


def arc(c, y, n, scale):
    a = n * scale * U
    c.path([(a * cos(t * pi / 24), y + 0.06 + 0.13 * (n * scale) ** 0.75 * sin(t * pi / 24)) for t in range(1, 24)],
           color="muted", width=0.45, smooth=True, arrow="<->")


@figure("a10-drvf-opening", size=(FULL, 2.75), alt=ALT)
def opening(c):
    for y, name in zip(Y, (r"\mathbb{Z}", r"\mathbb{Z}", r"\mathbb{Z}/2")):
        c.label((-4.1, y), name, pos="center")
    for n in top:
        c.point((2 * n * U, Y[0]), str(n), pos="below left", color="accent" if n == 0 else "ink", size="footnotesize")
        c.arrow((2 * n * U, Y[0] - 0.12), (2 * n * U, Y[1] + (0.75 if n else 0.14)), color="muted", width=0.4)
    for n in mid:
        c.point((n * U, Y[1]), str(n), pos="below", color="accent" if n == 0 else "ink", size="footnotesize")
    for n in (1, 2):
        arc(c, Y[0], n, 2)
    for n in range(1, 6):
        arc(c, Y[1], n, 1)
    for x, n in ((-0.9, 0), (0.9, 1)):
        c.point((x, Y[2]), str(n), pos="below", color="accent", size="footnotesize")
    c.arrow((-0.06, Y[1] - 0.38), (-0.84, 0.1), color="muted", width=0.4)
    for n in (1, -1):
        c.arrow((n * U, Y[1] - 0.38), (0.9 - (0.1 if n < 0 else 0.02), 0.12), color="accent", width=0.6)
    c.arrow((-4.1, Y[0] - 0.25), (-4.1, Y[1] + 0.25), color="ink", width=0.6, label="2", pos="left", at=0.5)
    c.arrow((-4.1, Y[1] - 0.25), (-4.1, Y[2] + 0.25), color="ink", width=0.6)
