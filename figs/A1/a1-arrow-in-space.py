"""A1, Chapter 1, fig:arrow-in-space.

The vector a = (1, 2, 2) in R^3 as an arrow. Dashed lines under it show the floor of its box, a rectangle with the
sides 1 and 2, the diagonal of the floor from O, and the vertical edge 2 from the far corner of the floor to the tip.

The method: the path from O along the floor and up has edges 1, 2, 2; the program checks that the length of a is 3.
"""

import math

from mhb.figlib import figure

A = (1, 2, 2)
assert math.sqrt(sum(x * x for x in A)) == 3


ALT = ("Axes x, y, z from O and a bold arrow a = (1, 2, 2). Dashed lines under it: a floor rectangle with the side "
       "1 on the x axis and the side 2 along the y axis, its diagonal from O, and an upright edge marked 2 from its "
       "far corner to the tip.")


@figure("a1-arrow-in-space", size=(3.2, 2.3), view=(48, 20), alt=ALT)
def arrow_in_space(c):
    x, y, z = A
    c.axes3((2.2, 3.0, 2.7))
    for p, q in [((0, 0, 0), (x, 0, 0)), ((x, 0, 0), (x, y, 0)), ((x, y, 0), (0, y, 0)),
                 ((x, y, 0), (x, y, z)), ((0, 0, 0), (x, y, 0))]:
        c.segment3(p, q, color="muted", width=0.5, dash="dashed")
    c.arrow3((0, 0, 0), A, color="accent", width=1.2, label=r"\mathbf{a} = (1,2,2)", pos="above")
    c.label((x * 0.5, 0, 0), "1", pos="above left", color="muted")
    c.label((x, y / 2, 0), "2", pos="below right", color="muted")
    c.label((x, y, z / 2), "2", pos="right", color="muted")
    c.label((0, 0, 0), "O", pos="below left")
