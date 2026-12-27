"""N15, Chapter 8, fig:aset-sheets. The real points of x^2 = y^2 z for z = 1, 1/4 and 0: the lines x = sy, x = -sy."""

import numpy as np

from mhb.figlib import FULL, figure

VALUES = [(1.0, "$z = 1$"), (0.25, r"$z = \frac14$"), (0.0, "$z = 0$")]
ALT = ("Three panels with the axes x and y. For z = 1 a solid line rises to the right and a dashed line falls, both "
       "through 0, with the slopes 1 and minus 1. For z = 1/4 both lines are steeper. For z = 0 there is one "
       "vertical line.")


@figure("n15-aset-sheets", size=(FULL, 2.0), panels=3, alt=ALT)
def draw(*cs):
    for c, (z, name) in zip(cs, VALUES):
        s = np.sqrt(z)
        y = np.linspace(-1, 1, 5)
        assert np.allclose((s * y) ** 2, y**2 * z)
        c.axes(-1.1, 1.1, -1.1, 1.1, xlabel="x", ylabel="y", xticks=[], yticks=[], over=0.2, zero="")
        c.segment((-s, -1), (s, 1), color="accent", width=1.4)
        if s > 0:
            c.segment((s, -1), (-s, 1), color="accent", width=1.4, dash="dashed")
        c.caption = name
