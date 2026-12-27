"""D14, Chapter 10, fig:ipsp-sum-check. The eight values of ex:ipsp-sum, summed over x_3, then x_2, then x_1.

The program computes all numbers from the polynomial.
"""

from itertools import product

from mhb.figlib import FULL, figure


def g(x, y, z):
    return (x + y - x * y) * (1 - x + x * z)


CUBE = {p: g(*p) for p in product((0, 1), repeat=3)}
SQUARE = {(x, y): CUBE[x, y, 0] + CUBE[x, y, 1] for x in (0, 1) for y in (0, 1)}
LINE = {x: SQUARE[x, 0] + SQUARE[x, 1] for x in (0, 1)}
assert list(CUBE.values()) == [0, 0, 1, 1, 0, 1, 0, 1]
assert SQUARE == {(0, 0): 0, (0, 1): 2, (1, 0): 1, (1, 1): 1} and LINE == {0: 2, 1: 2}
assert (LINE[0] + LINE[1]) == 4 and sum(g(7, y, z) for y in (0, 1) for z in (0, 1)) % 101 == 61

ALT = ("Three drawings from left to right. First a cube with the directions x 1 to the right, x 2 up and x 3 to the back, and a value at each corner. For x 1 = 0 the two lower corners have 0 and the two upper corners have 1. "
       "For x 1 = 1 the two front corners have 0 and the two back corners have 1. An arrow with the words sum over x 3 leads to a square with the values 0 and 2 on its left side and 1 and 1 on its right side. "
       "An arrow with the words sum over x 2 leads to a line in the direction x 1 with the values 2 at 0 and 2 at 1, and a coloured point r 1 further to the right with the value s 1 of r 1.")

A, B = 1.75, (0.75, 0.55)
R = 0.21


def value(c, p, v):
    c.circle(p, R, width=0.7, fill="white")
    c.label(p, str(v), pos="center", size="footnotesize")


@figure("d14-ipsp-sum-check", size=(FULL, 1.75), alt=ALT)
def draw(c):
    def at(p):
        return (A * p[0] + B[0] * p[2], A * p[1] + B[1] * p[2])

    for p in CUBE:
        for i in range(3):
            if p[i] == 0:
                q = tuple(1 if j == i else v for j, v in enumerate(p))
                c.segment(at(p), at(q), width=0.8, color="muted" if p[2] == 1 or i == 2 else "ink")
    for p, v in CUBE.items():
        value(c, at(p), v)
    c.label((A / 2, -0.1), "x_1", pos="below", size="footnotesize")
    c.label((-0.1, A / 2), "x_2", pos="left", size="footnotesize")
    c.label((A + B[0] / 2 + 0.1, B[1] / 2 - 0.05), "x_3", pos="below right", size="footnotesize")

    x0 = 5.3
    for x, y in SQUARE:
        for q in ((1, y), (x, 1)):
            if q != (x, y):
                c.segment((x0 + A * x, A * y), (x0 + A * q[0], A * q[1]), width=0.8)
    for (x, y), v in SQUARE.items():
        value(c, (x0 + A * x, A * y), v)
    c.label((x0 + A / 2, -0.1), "x_1", pos="below", size="footnotesize")
    c.label((x0 - 0.1, A / 2), "x_2", pos="left", size="footnotesize")

    x1 = 9.8
    c.arrow((x1 - 0.4, 0.9), (x1 + 4.0, 0.9), width=0.8)
    c.label((x1 + 4.0, 0.9), "x_1", pos="below", size="footnotesize")
    for x, v in LINE.items():
        value(c, (x1 + A * x, 0.9), v)
        c.label((x1 + A * x, 0.65), str(x), pos="below", size="footnotesize")
    c.point((x1 + 3.1, 0.9), color="accent", r=2.6)
    c.label((x1 + 3.1, 0.65), "r_1", pos="below", size="footnotesize", color="accent")
    c.label((x1 + 3.1, 1.1), "s_1(r_1)", pos="above", size="footnotesize", color="accent")
    for x, name in ((2.95, "x_3"), (7.55, "x_2")):
        c.arrow((x, 0.9), (x + 1.35, 0.9), width=1.2, color="accent")
        c.text((x + 0.67, 1.05), f"sum over ${name}$", pos="above", size="footnotesize")
    c.view(-0.6, 14.1, -0.65, 2.65)
