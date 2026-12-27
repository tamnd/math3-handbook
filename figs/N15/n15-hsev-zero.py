"""N15, Chapter 1, fig:hsev-zero. The real points of zw = 0 and of zw = c for four small c.

The program checks that the points of the curves satisfy zw = c.
"""

import numpy as np

from mhb.figlib import WIDE, figure

CS = (0.12, 0.4, -0.12, -0.4)
L = 2.0


def branch(c):
    x = np.geomspace(abs(c) / L, L, 90)
    y = c / x
    assert np.allclose(x * y, c)
    return np.column_stack([x, y])


ALT = ("The plane with the horizontal axis z and the vertical axis w. The two axes are thick and form a cross. In each of "
       "the four quadrants are two thin hyperbolas that come close to the cross and do not touch it. The curves for c = "
       "0.4 and c = -0.4 have labels.")


@figure("n15-hsev-zero", size=(WIDE * 0.7, 2.6), alt=ALT)
def zero(c):
    for v in CS:
        p = branch(v)
        for q in (p, -p):
            c.curve(q, color="muted", width=0.8)
    c.segment((-L, 0), (L, 0), color="accent", width=2.0)
    c.segment((0, -L), (0, L), color="accent", width=2.0)
    c.label((L, 0), "z", pos="right")
    c.label((0, L), "w", pos="above")
    c.label((0.75, 0.75), "zw = 0.4", pos="above right", color="muted", size="footnotesize")
    c.label((-0.75, 0.75), "zw = -0.4", pos="above left", color="muted", size="footnotesize")
    c.view(-2.3, 2.4, -2.1, 2.4)
