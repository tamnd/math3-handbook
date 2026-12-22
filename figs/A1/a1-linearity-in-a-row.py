"""A1, Chapter 7, fig:linearity-in-a-row. The area is linear in one edge: heights over the line of u add.

u = (3, 0), v = (0.5, 1), w = (1, 1.5). (a) The parallelograms on u, v (area 3) and on u, w (area 4.5, drawn on top
of the first, from the tip of v). (b) The parallelogram on u, v + w = (1.5, 2.5), area 7.5. The method: the program
checks D(u, v + w) = D(u, v) + D(u, w) and that the heights 1 and 1.5 add to 2.5.
"""

from c7kit import det2

from mhb.figlib import FULL, figure, style

U, V, W = (3, 0), (0.5, 1), (1, 1.5)
VW = (V[0] + W[0], V[1] + W[1])
assert det2(U, V) == 3 and det2(U, W) == 4.5 and det2(U, VW) == 7.5 == det2(U, V) + det2(U, W)
assert V[1] + W[1] == VW[1] == 2.5


def add(p, q):
    return (p[0] + q[0], p[1] + q[1])


ALT = ("(a) Arrow u on a base line, v from its start, w from the tip of v. A grey parallelogram on u, v is marked "
       "3; a tinted one on u, w above it, 4.5. A side scale shows heights 1 and 1.5. (b) One parallelogram on u and "
       "v + w, marked 7.5, same scale.")


@figure("a1-linearity-in-a-row", size=(FULL, 1.9), panels=2, alt=ALT)
def linearity(a, b):
    for c in (a, b):
        c.view(-0.4, 5.2, -0.4, 2.9)
        c.line((-0.4, 0), (5.2, 0), color="muted")
    a.region([(0, 0), U, add(U, V), V], color="muted", k=0.8, edge="ink", width=style.CTRL)
    a.region([V, add(V, U), add(add(V, U), W), add(V, W)], color="accent", k=0.8, edge="ink", width=style.CTRL)
    a.arrow((0, 0), U, label=r"\mathbf{u}", pos="below", at=0.5)
    a.arrow((0, 0), V, label=r"\mathbf{v}", pos="left")
    a.arrow(V, add(V, W), label=r"\mathbf{w}", pos="left")
    a.label((1.75, 0.5), "3", pos="center")
    a.label((2.75, 1.75), "4.5", pos="center")
    b.region([(0, 0), U, add(U, VW), VW], color="accent", k=0.75, edge="ink", width=style.CTRL)
    b.arrow((0, 0), U, label=r"\mathbf{u}", pos="below", at=0.5)
    b.arrow((0, 0), VW, label=r"\mathbf{v} + \mathbf{w}", pos="left")
    b.label((2.25, 1.25), "7.5", pos="center")
    for c in (a, b):
        c.segment((4.9, 0), (4.9, 1), color="ink", width=style.CTRL)
        c.segment((4.9, 1), (4.9, 2.5), color="accent", width=style.CTRL)
        c.label((4.9, 0.5), "1", pos="right", size="small")
        c.label((4.9, 1.75), "1.5", pos="right", size="small")
    a.caption = r"areas $3$ and $4.5$"
    b.caption = r"area $3 + 4.5 = 7.5$"
