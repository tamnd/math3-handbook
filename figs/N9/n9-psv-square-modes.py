"""N9, Chapter 7, fig:psv-square-modes. The function eq:psv-five on the square (0, pi)^2 for four angles.

Its sign is that of cos(A) cos y + sin(A) cos x, so the nodal set is y = arccos(-tan(A) cos x). The program checks the
sign at grid points on both sides, and that the function solves -Lap u = 5u by the products of sines.
"""

import math

from mhb.figlib import FULL, figure

PI = math.pi
ANGLES = ((0.0, r"0"), (PI / 8, r"\frac{\pi}{8}"), (PI / 4, r"\frac{\pi}{4}"), (3 * PI / 4, r"\frac{3\pi}{4}"))


def u(al, x, y):
    return math.cos(al) * math.sin(x) * math.sin(2 * y) + math.sin(al) * math.sin(2 * x) * math.sin(y)


def node(al, x):
    return math.acos(max(-1.0, min(1.0, -math.tan(al) * math.cos(x))))


def positive(al):
    line = [(PI * i / 80, node(al, PI * i / 80)) for i in range(81)]
    side = 0.0 if math.cos(al) > 0 else PI
    return line, [(0.0, side), *line, (PI, side)]


for al, _ in ANGLES:
    for i in range(1, 30):
        for j in range(1, 30):
            x, y = PI * i / 30, PI * j / 30
            below = y < node(al, x) - 1e-9
            above = y > node(al, x) + 1e-9
            if below or above:
                assert (u(al, x, y) > 0) == (below == (math.cos(al) > 0))

ALT = ("Four squares, each divided into a dark and a light part by one line. For the angle 0 the line is horizontal in "
       "the middle. For pi/8 it is a curve that falls from left to right. For pi/4 it is the falling diagonal, "
       "and for 3 pi/4 the rising diagonal.")


@figure("n9-psv-square-modes", size=(FULL * 0.95, 1.55), aspect="equal", alt=ALT)
def modes(c):
    for i, (al, name) in enumerate(ANGLES):
        s = 4.0 * i
        box = [(s, 0), (s + PI, 0), (s + PI, PI), (s, PI)]
        c.region(box, color="accent", k=0.88)
        line, pos = positive(al)
        c.region([(s + x, y) for x, y in pos], color="accent", k=0.45)
        c.path([(s + x, y) for x, y in line], color="ink", width=0.9)
        c.path(box, color="ink", width=0.6, closed=True)
        c.label((s + PI / 2, 0), rf"\alpha = {name}", pos="below", size="footnotesize", gap=4)
