"""C21, Chapter 7, fig:rpgm-self-generation. A self-generating set of the prisoner's dilemma for delta = 3/4.

L is the segment of the line 3x + 2y = 15 from (13/3, 1) to (3, 3), and L' is its mirror image. A point (x, y) of L
with y <= 9/4 is the value (1 - delta) u(D, C) + delta gamma of the profile (D, C) with the promise
gamma = ((4x - 5)/3, 4y/3), and gamma lies on L again. The figure shows this for the point (4, 3/2), with the promise
(11/3, 2). The program checks the map on a grid of points of L: the promise lies on L, and the value is the point.
"""

from fractions import Fraction as Fr

from mhb.figlib import figure

D = Fr(3, 4)
U_DC = (Fr(5), Fr(0))
A, B = (Fr(13, 3), Fr(1)), (Fr(3), Fr(3))


def on_L(q):
    return 3 * q[0] + 2 * q[1] == 15 and 1 <= q[1] <= 3


def promise(q):
    return ((4 * q[0] - 5) / 3, 4 * q[1] / 3)


for k in range(0, 61):
    y = 1 + Fr(5, 4) * Fr(k, 60)
    q = ((15 - 2 * y) / 3, y)
    assert on_L(q) and y <= Fr(9, 4)
    g = promise(q)
    assert on_L(g)
    assert tuple((1 - D) * U_DC[i] + D * g[i] for i in range(2)) == q

X = (Fr(4), Fr(3, 2))
G = promise(X)
assert on_L(X) and G == (Fr(11, 3), Fr(2))

IR = [(1, 1), A, B, (Fr(1), Fr(13, 3))]
ALT = ("Axes for the payoffs of the two players from 0 to 5. The feasible and individually rational payoffs form a "
       "shaded quadrilateral with the corners (1, 1), (13/3, 1), (3, 3) and (1, 13/3). Two thick segments run from "
       "(3, 3) to (13/3, 1) and from (3, 3) to (1, 13/3), and a dot marks (1, 1). A dashed segment joins u(D, C) = "
       "(5, 0) to the promise gamma = (11/3, 2) on the thick segment, and it passes through the point x = (4, 3/2), "
       "which also lies on that segment.")


def f(q):
    return (float(q[0]), float(q[1]))


@figure("c21-rpgm-self-generation", size=(2.9, 2.9), alt=ALT)
def selfgen(p):
    p.view(-0.6, 6.0, -0.6, 6.0)
    p.axes(0, 5.4, 0, 5.4, xlabel="u_1", ylabel="u_2", xticks=[1, 3, 5], yticks=[1, 3, 5])
    p.region([f(q) for q in IR], color="accent", k=0.25)
    p.polygon([(1, 1), (5, 0), (3, 3), (0, 5)], color="muted", width=0.6)
    p.segment(f(A), f(B), color="accent", width=2.0)
    p.segment((1, 13 / 3), (3, 3), color="accent", width=2.0)
    p.point((1, 1), None)
    p.segment(f(U_DC), f(G), dash="dashed", width=0.8)
    p.point(f(U_DC), None)
    p.label((5.1, 0.55), "u(D, C)", pos="right")
    p.point(f(X), "x", pos="right")
    p.point(f(G), r"\gamma", pos="left")
    p.label((3.85, 2.75), "L", pos="center")
    p.label((2.0, 4.1), "L'", pos="center")
