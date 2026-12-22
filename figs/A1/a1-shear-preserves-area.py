"""A1, Chapter 7, fig:shear-preserves-area. A shear keeps the area: base u, height 2, area 6, before and after.

u = (3, 0), v = (0.5, 2) and t = 1, so v + t u = (3.5, 2). The method: the program checks that both tips have the
height 2 over the line of u and that both signed areas are 6, and draws the line through the tips parallel to u.
"""

from c7kit import det2

from mhb.figlib import figure, style

U, V, T = (3, 0), (0.5, 2), 1
VT = (V[0] + T * U[0], V[1] + T * U[1])
assert VT == (3.5, 2) and V[1] == VT[1] == 2
assert det2(U, V) == det2(U, VT) == 6


ALT = ("Arrows u along the bottom and v from its start span a grey parallelogram; a tinted one on u and the long "
       "arrow v + t u shares the base. Both tips lie on one dashed line parallel to u, and a mark at the right "
       "gives the height 2.")


@figure("a1-shear-preserves-area", size=(3.2, 1.8), alt=ALT)
def shear(c):
    c.view(-0.5, 7.0, -0.5, 2.6)
    c.line((-0.5, 2), (7.0, 2), color="muted", dash="dashed")
    c.region([(0, 0), U, (U[0] + V[0], 2), V], color="muted", k=0.85, edge="muted", width=style.CTRL)
    c.region([(0, 0), U, (U[0] + VT[0], 2), VT], color="accent", k=0.8, edge="accent", width=style.CTRL)
    c.arrow((0, 0), U, label=r"\mathbf{u}", pos="below", at=0.5)
    c.arrow((0, 0), V, label=r"\mathbf{v}", pos="left", at=0.6)
    c.arrow((0, 0), VT, label=r"\mathbf{v} + t\mathbf{u}", pos="above", color="accent")
    c.segment((6.75, 0), (6.75, 2), color="ink", width=style.CTRL)
    c.label((6.75, 1), "2", pos="right")
