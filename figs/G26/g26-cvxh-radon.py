"""G26, Chapter 1, fig:cvxh-radon. The two kinds of Radon partition of four points in the plane.

Left: the corners of a square, x_1 = (0, 0), x_2 = (2, 0), x_3 = (0, 2), x_4 = (2, 2). The relation
x_1 - x_2 - x_3 + x_4 = 0 splits them into {x_1, x_4} and {x_2, x_3}, and the diagonals meet at (1, 1). Right: a
triangle x_1 = (0, 0), x_2 = (3, 0), x_3 = (1, 3) with x_4 = (1, 1) inside, where
x_4 = 4/9 x_1 + 2/9 x_2 + 1/3 x_3. The program checks both relations.
"""

from fractions import Fraction as F

from mhb.figlib import FULL, figure, tint

SQ = [(0, 0), (2, 0), (0, 2), (2, 2)]
assert tuple(SQ[0][k] - SQ[1][k] - SQ[2][k] + SQ[3][k] for k in (0, 1)) == (0, 0)
TR = [(0, 0), (3, 0), (1, 3), (1, 1)]
L = (F(4, 9), F(2, 9), F(1, 3))
assert sum(L) == 1 and tuple(sum(l * TR[i][k] for i, l in enumerate(L)) for k in (0, 1)) == TR[3]

ALT = ("Two pictures of four points. Left: the corners of a square. The two diagonals are drawn, one in colour and "
       "one in black, and they cross at the centre. Right: a shaded triangle with a fourth point inside it. That point "
       "is its own hull and lies in the triangle of the other three points.")


@figure("g26-cvxh-radon", size=(FULL * 0.75, 1.9), panels=2, alt=ALT)
def radon(a, b):
    a.view(-0.7, 2.7, -0.6, 2.6)
    a.segment(SQ[0], SQ[3], color="accent", width=1.2)
    a.segment(SQ[1], SQ[2], color="ink", width=1.2)
    for i, (p, pos) in enumerate(zip(SQ, ("below left", "below right", "above left", "above right"))):
        a.point(p, rf"x_{i + 1}", pos=pos)
    a.point((1, 1), color="accent", hollow=True, r=2.2)
    b.view(-0.6, 3.6, -0.6, 3.5)
    b.region(TR[:3], color="muted", edge="ink")
    for i, (p, pos) in enumerate(zip(TR, ("below left", "below right", "above", "right"))):
        b.point(p, rf"x_{i + 1}", pos=pos, color="accent" if i == 3 else "ink")
