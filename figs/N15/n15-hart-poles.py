"""N15, Chapter 2, fig:hart-poles. A pole in the plane, and curves of poles in two variables.

The program checks that each real curve satisfies its equation, goes through the origin and leaves the small ball.
"""

import numpy as np

from mhb.figlib import WIDE, figure

HOLE, W = 0.55, 1.5
s = np.linspace(-W, W, 121)
LINE = np.column_stack([0 * s, s])
PARABOLA = np.column_stack([s ** 2, s])[np.abs(s) <= np.sqrt(W)]
DIAGONAL = np.column_stack([s, s])
for curve, g in ((LINE, lambda z, w: z), (PARABOLA, lambda z, w: z - w ** 2), (DIAGONAL, lambda z, w: z - w)):
    assert np.allclose(g(curve[:, 0], curve[:, 1]), 0)
    size = np.hypot(curve[:, 0], curve[:, 1])
    assert size.min() < 1e-12 and size[0] > HOLE and size[-1] > HOLE

ALT = ("Two pictures with a dashed circle around the origin. Left: a plane with the axes Re z and Im z and one dot in "
       "the middle of the circle. Right: the axes z and w. A vertical line, a diagonal line and a parabola that opens to "
       "the right go through the origin, leave the circle and go on to the edge of the picture.")


@figure("n15-hart-poles", size=(WIDE, 2.15), panels=2, alt=ALT)
def poles(a, b):
    for c in (a, b):
        c.view(-1.95, 2.15, -1.95, 1.95)
    a.axes(-W, W, -W, W, xlabel=r"\operatorname{Re} z", ylabel=r"\operatorname{Im} z", xticks=(), yticks=(), zero="",
           over=0.1)
    b.axes(-W, W, -W, W, xlabel="z", ylabel="w", xticks=(), yticks=(), zero="", over=0.1)
    for c in (a, b):
        c.circle((0, 0), HOLE, color="muted", width=0.8, dash="dashed")
    a.point((0, 0), color="accent", r=2.8)
    for curve in (LINE, PARABOLA, DIAGONAL):
        b.path(curve, color="accent", width=1.4)
    b.label((-0.08, -1.2), "z = 0", pos="left", size="footnotesize", color="accent")
    b.label((0.85, -1.5), "z = w^2", pos="center", size="footnotesize", color="accent")
    b.label((1.12, 1.5), "z = w", pos="above", size="footnotesize", color="accent")
    a.caption, b.caption = "one variable", "two variables"
