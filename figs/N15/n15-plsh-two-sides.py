"""N15, Chapter 4, fig:plsh-two-sides. The unit sphere near (1, 0) and the complex line z = 1.

The program checks that the line z = 1 lies outside the ball except for one point, and that the discs of the right panel
lie outside the closed ball.
"""

import numpy as np

from mhb.figlib import WIDE, figure

T = np.linspace(-np.arcsin(0.5), np.arcsin(0.5), 61)
ARC = np.column_stack([np.cos(T), np.sin(T)])
u = np.linspace(-0.5, 0.5, 101)
assert np.allclose(1 + u ** 2 >= 1, True) and np.count_nonzero(np.isclose(1 + u ** 2, 1, atol=1e-12)) == 1
SHIFTS = (1.04, 1.08, 1.12)
assert min(SHIFTS) > 1

ALT = ("Two charts near the point (1, 0), with Re z to the right and Re w upward. An arc of the unit circle goes "
       "through this point, and the vertical line z = 1 touches it there. Left: the region to the left of the arc is "
       "shaded. Right: the region to the right of the arc is shaded, and three short vertical segments lie in it, to "
       "the right of the line.")


@figure("n15-plsh-two-sides", size=(WIDE, 2.2), panels=2, alt=ALT)
def two_sides(a, b):
    arc = list(map(tuple, ARC))
    a.region([(0.55, -0.5), *arc, (0.55, 0.5)], k=0.84)
    b.region([(1.42, -0.5), *arc, (1.42, 0.5)], k=0.84)
    for c in (a, b):
        c.view(0.5, 1.6, -0.62, 0.64)
        c.path([(0.55, 0), (1.42, 0)], color="muted", width=0.5, arrow="->")
        c.label((1.42, 0), r"\operatorname{Re} z", pos="right", size="footnotesize")
        c.path(ARC, color="accent", width=1.3)
        c.path([(1, -0.56), (1, 0.52)], color="ink", width=0.9)
        c.label((1, 0.52), "z = 1", pos="above", size="footnotesize")
        c.point((1, 0), r=2.2)
    for x in SHIFTS:
        b.path([(x, -0.2), (x, 0.2)], color="ink", width=0.7)
        b.point((x, -0.2), r=1.2)
        b.point((x, 0.2), r=1.2)
    a.label((1, 0), "(1, 0)", pos="below right", size="footnotesize")
    b.label((1, 0), "(1, 0)", pos="below left", size="footnotesize")
    a.caption, b.caption = "inside the sphere", "outside the sphere"
