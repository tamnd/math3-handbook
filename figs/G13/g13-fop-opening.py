"""G13, Chapter 12, fig:fop-opening. The solutions of x^2 + y^2 = 1 over R, over F_13 and over Z/8."""

from math import cos, pi, sin

from mhb.figlib import FULL, figure

SIDE = 3.0                                         # the side of each of the three pictures


def solutions(m):
    return {(x, y) for x in range(m) for y in range(m) if (x * x + y * y - 1) % m == 0}


F13, Z8 = solutions(13), solutions(8)
assert len(F13) == 12 and len(Z8) == 16
ALT = ("Three pictures. Left, the unit circle with its two axes. In the middle, a square grid of 13 times 13 dots, and "
       "12 of them are marked. Right, a square grid of 8 times 8 dots, and 16 of them are marked. Each of these "
       "has one odd coordinate, and the other coordinate is 0 or 4.")


def ring(c, x0, m, marked):
    step = SIDE / (m - 1)
    for x in range(m):
        for y in range(m):
            p = (x0 + x * step, y * step)
            if (x, y) in marked:
                c.point(p, color="accent", r=2.4)
            else:
                c.point(p, color="muted", r=0.6)
    c.label((x0, 0), "0", pos="below", gap=4, size="footnotesize")
    c.label((x0 + SIDE, 0), str(m - 1), pos="below", gap=4, size="footnotesize")
    c.label((x0, SIDE), str(m - 1), pos="left", gap=4, size="footnotesize")


@figure("g13-fop-opening", size=(FULL, 2.0), alt=ALT)
def opening(c):
    h, r = SIDE / 2, 1.25
    c.segment((-0.05, h), (SIDE + 0.05, h), color="muted", width=0.5)
    c.segment((h, -0.05), (h, SIDE + 0.05), color="muted", width=0.5)
    c.curve([(h + r * cos(2 * pi * i / 120), h + r * sin(2 * pi * i / 120)) for i in range(121)], color="accent",
            width=1.4)
    ring(c, 4.2, 13, F13)
    ring(c, 8.4, 8, Z8)
    for x, name in ((h, r"\mathbb{R}"), (4.2 + h, r"\mathbb{F}_{13}"), (8.4 + h, r"\mathbb{Z}/8")):
        c.label((x, -0.55), name, pos="below", gap=2)
