"""N5, Chapter 3, fig:cint-curves.

(a) The segment gamma_1 = [0, 2] and the upper half gamma_2 of the circle C(1, 1) from 2 to 0. Joined, they make a
closed curve of length 2 + pi, about 5.142. (b) The arc gamma_2 and its reverse -gamma_2, drawn side by side.

The method: the program samples the two pieces, adds the lengths of the polygons and checks the length 2 + pi to
three decimals.
"""

import math

from mhb.figlib import FULL, figure

M = 2000
ARC = [(1 + math.cos(math.pi * k / M), math.sin(math.pi * k / M)) for k in range(M + 1)]
SEG = [(2 * k / M, 0.0) for k in range(M + 1)]


def length(p):
    return sum(math.dist(p[i], p[i + 1]) for i in range(len(p) - 1))


L = length(SEG) + length(ARC)
assert abs(L - (2 + math.pi)) < 1e-3 and abs(L - 5.142) < 1e-3
ALT = ("Two panels. Left: a half disc over the segment from 0 to 2. The segment gamma_1 runs from 0 to 2 with an "
       "arrow to the right, and the half circle gamma_2 runs from 2 back over the top to 0. Right: the same half "
       "circle drawn twice, once from 2 to 0 as gamma_2 and once from 0 to 2 as minus gamma_2, with arrows in "
       "opposite directions.")


def arrow_on(c, pts, i, color):
    c.arrow(pts[i], pts[i + 60], color=color)


@figure("n5-cint-curves", size=(FULL, 1.6), panels=2, aspect="equal", alt=ALT)
def curves(a, b):
    for cv in (a, b):
        cv.view(-0.4, 2.4, -0.35, 1.3)
    a.curve(SEG, color="series1")
    a.curve(ARC, color="series2")
    arrow_on(a, SEG, 900, "series1")
    arrow_on(a, ARC, 900, "series2")
    a.point((0, 0), "0", pos="below")
    a.point((2, 0), "2", pos="below")
    a.label((1, -0.05), r"\gamma_1", pos="below")
    a.label((1, 1), r"\gamma_2", pos="above")
    a.caption = r"$\gamma_1 + \gamma_2$"
    inner = [(1 + 0.8 * (x - 1), 0.8 * y) for x, y in ARC]
    b.curve(ARC, color="series2")
    arrow_on(b, ARC, 900, "series2")
    back = inner[::-1]
    b.curve(back, color="series3", dash="dashed")
    arrow_on(b, back, 900, "series3")
    b.point((0, 0), "0", pos="below")
    b.point((2, 0), "2", pos="below")
    b.label((1, 1), r"\gamma_2", pos="above")
    b.label((1, 0.8), r"-\gamma_2", pos="below")
    b.caption = r"$\gamma_2$ and $-\gamma_2$"
