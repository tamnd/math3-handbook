"""A1, Chapter 7, fig:signed-area. One parallelogram, two orders of its edges, two signs.

(a) From u = (3, 1) to v = (1, 2) the turn is counterclockwise and D(u, v) = 3 * 2 - 1 * 1 = 5. (b) From v to u it is
clockwise and D(v, u) = -5. The method: the program computes both signed areas and draws the arc of the turn from the
first edge to the second, the short way round.
"""

from c7kit import det2, turn

from mhb.figlib import figure

U, V = (3, 1), (1, 2)
assert det2(U, V) == 5 and det2(V, U) == -5


ALT = ("Two copies of a shaded parallelogram on arrows u, the flatter, and v. (a) u is labelled u first; a curved "
       "arrow turns from u to v; inside is 5. (b) v is labelled v first; a curved arrow turns from v to u; inside "
       "is minus 5.")


@figure("a1-signed-area", size=(4.5, 2.0), panels=2, alt=ALT)
def signed_area(a, b):
    for c, first, second, names, val in ((a, U, V, (r"\mathbf{u}", r"\mathbf{v}"), 5),
                                        (b, V, U, (r"\mathbf{v}", r"\mathbf{u}"), -5)):
        c.view(-0.4, 4.4, -0.4, 3.3)
        tip = (U[0] + V[0], U[1] + V[1])
        c.region([(0, 0), U, tip, V], color="accent", k=0.85, edge="ink", width=0.5)
        c.arrow((0, 0), first, label=names[0] + r"\ \text{first}", width=1.2, pos="below right" if first == U
                else "left")
        c.arrow((0, 0), second, label=names[1], pos="left" if second == V else "below right")
        turn(c, first, second, r=0.75)
        c.label((tip[0] / 2, tip[1] / 2), rf"{val}", pos="center")
    a.caption = "counterclockwise, $+5$"
    b.caption = "clockwise, $-5$"
