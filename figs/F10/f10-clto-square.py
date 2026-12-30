"""F10, Chapter 10, fig:clto-square. Stability of covers under pullback.

A finite model: the object c is a grid of points in the rectangle [0, 4] x [0, 2], and the images of the covering
family f1, f2 are the parts with x <= 2.5 and with x >= 1.5. The object d is a grid in [0, 3] x [0, 1.5], and theta
sends (a, b) to (4 (a / 3)^2, 4 b / 3). The images of the pullbacks p1, p2 are the preimages theta^* im f_i, the
parts with a <= 3 sqrt(2.5 / 4) and a >= 3 sqrt(1.5 / 4). The program computes the preimages on the grid, checks
that they agree with these bounds, and checks that their union is all of d.
"""

import math

from mhb.figlib import FULL, figure, tint

C = [(i / 4, j / 4) for i in range(17) for j in range(9)]
D = [(i / 4, j / 4) for i in range(13) for j in range(7)]


def theta(p):
    a, b = p
    return (4 * (a / 3) ** 2, 4 * b / 3)


IM = [lambda q: q[0] <= 2.5, lambda q: q[0] >= 1.5]
assert all(any(f(q) for f in IM) for q in C)                       # f1, f2 cover c
PRE = [[p for p in D if f(theta(p))] for f in IM]
assert set(PRE[0]) | set(PRE[1]) == set(D)                          # the pullbacks cover d
B1, B2 = 3 * math.sqrt(2.5 / 4), 3 * math.sqrt(1.5 / 4)
assert all((p[0] <= B1 + 1e-9) == (p in PRE[0]) for p in D)
assert all((p[0] >= B2 - 1e-9) == (p in PRE[1]) for p in D)
assert B2 < B1

ALT = ("Left: a rectangle d with two overlapping shaded strips, theta star of im f 1 on the left and theta star of im "
       "f 2 on the right, which together fill d. Right: a larger rectangle c with two overlapping shaded strips im "
       "f 1 and im f 2 that fill c. An arrow theta goes from d to c.")

OX = 4.4                                                             # c is drawn shifted right by OX


def strip(c, x0, x1, y0, y1, color):
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=tint(color, 0.55), color=None, opacity=0.55)


@figure("f10-clto-square", size=(FULL * 0.85, 1.75), alt=ALT)
def square(c):
    c.view(-0.4, OX + 4.4, -0.55, 2.55)
    strip(c, 0.0, B1, 0.0, 1.5, "series1")
    strip(c, B2, 3.0, 0.0, 1.5, "series2")
    c.polygon([(0, 0), (3, 0), (3, 1.5), (0, 1.5)], color="ink", width=0.6)
    strip(c, OX, OX + 2.5, 0.0, 2.0, "series1")
    strip(c, OX + 1.5, OX + 4.0, 0.0, 2.0, "series2")
    c.polygon([(OX, 0), (OX + 4, 0), (OX + 4, 2), (OX, 2)], color="ink", width=0.6)
    c.label((1.5, 1.5), "d", pos="above", size="footnotesize")
    c.label((OX + 2.0, 2.0), "c", pos="above", size="footnotesize")
    c.label((B1 / 2, 1.15), "\\theta^\\ast \\operatorname{im} f_1", pos="center", size="scriptsize")
    c.label(((B2 + 3.0) / 2, 0.35), "\\theta^\\ast \\operatorname{im} f_2", pos="center", size="scriptsize")
    c.label((OX + 1.25, 1.5), "\\operatorname{im} f_1", pos="center", size="scriptsize")
    c.label((OX + 2.75, 0.5), "\\operatorname{im} f_2", pos="center", size="scriptsize")
    c.arrow((3.2, 0.9), (OX - 0.2, 0.9), label="\\theta", pos="above", at=0.5)
    c.text((3.0 / 2, -0.25), "the pullbacks $p_1, p_2$ cover $d$", pos="center", size="scriptsize")
    c.text((OX + 2.0, -0.25), "$f_1, f_2$ cover $c$", pos="center", size="scriptsize")
