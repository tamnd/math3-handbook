"""A6, Chapter 10, fig:ssm-operators. The unit square under D = diag(2, 3) and under the Jordan block J.

Left: the square and its image under D, a rectangle, with the two invariant axes in the accent colour. Right: the
square and its image under J = [[2, 1], [0, 2]], a parallelogram, with the first axis in the accent colour and the
diagonal line moved to the line of J(1, 1) = (3, 2). The program applies the matrices to the corners and checks
that the first axis is the only invariant line of J among the lines through the corners.
"""

from mhb.figlib import FULL, figure

SQ = [(0, 0), (1, 0), (1, 1), (0, 1)]
D = ((2, 0), (0, 3))
J = ((2, 1), (0, 2))


def apply(m, p):
    return (m[0][0] * p[0] + m[0][1] * p[1], m[1][0] * p[0] + m[1][1] * p[1])


def parallel(u, v):
    return u[0] * v[1] - u[1] * v[0] == 0


assert [apply(D, p) for p in SQ] == [(0, 0), (2, 0), (2, 3), (0, 3)]
assert [apply(J, p) for p in SQ] == [(0, 0), (2, 0), (3, 2), (1, 2)]
assert [parallel(apply(J, p), p) for p in SQ[1:]] == [True, False, False]

ALT = ("Two panels. Left: the unit square and its image under diag 2, 3, a rectangle of width 2 and height 3, with "
       "both axes in the accent colour. Right: the unit square and its image under the Jordan block J, a "
       "parallelogram with corners 0, (2, 0), (3, 2) and (1, 2). The first axis is in the accent colour, and a "
       "dashed arrow shows the diagonal moving to the line through (3, 2).")

S = 0.55


def sc(p, x0=0.0):
    return (x0 + S * p[0], S * p[1])


@figure("a6-ssm-operators", size=(FULL, 2.0), alt=ALT)
def operators(c):
    for x0, m in ((0.0, D), (3.0, J)):
        c.region([sc(apply(m, p), x0) for p in SQ], color="accent", k=0.88)
        c.polygon([sc(p, x0) for p in SQ], color="muted", width=0.6)
        c.polygon([sc(apply(m, p), x0) for p in SQ], color="ink", width=0.8)
        c.path([sc((-0.3, 0), x0), sc((3.4, 0), x0)], color="accent", width=1.0)
    c.path([sc((0, -0.3)), sc((0, 3.4))], color="accent", width=1.0)
    c.path([sc((0, -0.3), 3.0), sc((0, 3.4), 3.0)], color="muted", width=0.5)
    c.label(sc((1, 3)), "D", pos="above right", size="footnotesize")
    c.label(sc((3, 2), 3.0), "J", pos="right", size="footnotesize")
    c.path([sc((0, 0), 3.0), sc((1.6, 1.6), 3.0)], color="muted", width=0.5, dash="dashed")
    c.arrow(sc((1.1, 1.1), 3.0), sc((2.85, 1.9), 3.0), color="muted", width=0.5, dash="dashed")
