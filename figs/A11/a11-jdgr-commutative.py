"""A11, Chapter 3, fig:jdgr-commutative. The commutative group G of the matrices [[a, b], [0, a]] with a != 0.

The group is drawn as the plane of the pairs (a, b), with the dashed line a = 0 left out. The semisimple elements
form the line b = 0 and the unipotent elements form the line a = 1. The program checks that the product of
matrices is (a, b)(c, d) = (ac, ad + bc), so that G is commutative, and that g = (2, 1.5) has g_s = (2, 0) and
g_u = (1, 0.75), with g = g_s g_u. The point g_u lies on the line through the origin and g, since b / a is
constant on that line.
"""

import math

from mhb.figlib import FULL, figure


def mat(p):
    return [[p[0], p[1]], [0.0, p[0]]]


def matmul(x, y):
    return [[sum(x[i][l] * y[l][j] for l in range(2)) for j in range(2)] for i in range(2)]


def mul(p, q):
    return (p[0] * q[0], p[0] * q[1] + p[1] * q[0])


for p, q in [((2.0, 1.0), (0.5, -3.0)), ((-1.0, 0.2), (3.0, 1.0))]:
    m = matmul(mat(p), mat(q))
    r = mul(p, q)
    assert math.isclose(m[0][0], r[0]) and math.isclose(m[0][1], r[1]) and math.isclose(m[1][0], 0.0)
    assert math.isclose(m[1][1], r[0])
    assert all(math.isclose(u, v) for u, v in zip(mul(p, q), mul(q, p)))

G = (2.0, 1.5)
GS = (G[0], 0.0)
GU = (1.0, G[1] / G[0])
assert all(math.isclose(u, v) for u, v in zip(GU, (1.0, 0.75)))
assert all(math.isclose(u, v) for u, v in zip(mul(GS, GU), G))
assert all(math.isclose(u, v) for u, v in zip(mul(GU, GS), G))
assert math.isclose(GU[1] / GU[0], G[1] / G[0])

ALT = ("A plane with a horizontal axis a and a vertical axis b. The vertical line a = 0 is dashed, since it is not in "
       "the group. The horizontal line b = 0 is drawn in the accent color and labelled G_s. The vertical line a = 1 "
       "is drawn in the accent color and labelled G_u. Three dots: g at (2, 1.5), g_s at (2, 0) below it, and g_u "
       "at (1, 0.75). A dashed line goes from the origin through g_u to g, and a dashed line goes down from g to g_s.")


@figure("a11-jdgr-commutative", size=(FULL * 0.65, 2.3), alt=ALT)
def commutative(c):
    c.segment((-0.9, 0), (2.8, 0), color="muted", width=0.5, arrow="->")
    c.label((2.8, 0), "a", pos="below", gap=3, color="muted")
    c.segment((0, -0.7), (0, 2.0), color="muted", width=0.5, dash="dashed", arrow="->")
    c.label((0, 2.0), "b", pos="left", gap=3, color="muted")
    c.label((0, -0.7), "a = 0", pos="right", gap=3, color="muted", size="footnotesize")
    c.segment((-0.9, 0), (-0.06, 0), color="accent", width=1.2)
    c.segment((0.06, 0), (2.6, 0), color="accent", width=1.2)
    c.label((2.35, 0), "G_s", pos="above", gap=4, color="accent")
    c.segment((1, -0.7), (1, 2.0), color="accent", width=1.2)
    c.label((1, 1.85), "G_u", pos="right", gap=4, color="accent")
    c.segment((0, 0), (2.4, 1.8), color="muted", width=0.5, dash="dashed")
    c.segment(G, GS, color="muted", width=0.5, dash="dashed")
    c.point((1, 0), r=1.6, color="ink")
    c.label((1, 0), "e", pos="below right", gap=3)
    c.point(G, r=2.0)
    c.label(G, "g", pos="right", gap=4)
    c.point(GS, r=2.0)
    c.label(GS, "g_s", pos="below", gap=4)
    c.point(GU, r=2.0)
    c.label(GU, "g_u", pos="left", gap=5)
