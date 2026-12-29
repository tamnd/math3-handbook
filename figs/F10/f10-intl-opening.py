"""F10, Chapter 6, fig:intl-opening. The function x on the line, with an interval that misses 0 and one around 0.

On the open interval U = (0.7, 1.8) the function x has no zero, so it has the inverse 1/x there. On the open
interval V = (-0.5, 0.6) around 0 it has the zero 0, so it has no inverse on V, and it is not zero on V either. The
program samples both intervals and checks these three claims.
"""

import numpy as np

from mhb.figlib import FULL, figure

U = (0.7, 1.8)
V = (-0.5, 0.6)
su = np.linspace(U[0], U[1], 201)[1:-1]
sv = np.linspace(V[0], V[1], 221)[1:-1]
assert np.all(su != 0)                      # x has no zero on U, so 1/x exists there
assert np.any(np.isclose(sv, 0.0))          # x has a zero in V, so x has no inverse on V
assert np.any(np.abs(sv) > 0.1)             # x is not the zero function on V

ALT = ("Axes with the line y = x through the origin. A dot marks the zero at the origin. Below the axis, a thick "
       "interval from 0.7 to 1.8 is labeled x invertible. Lower down, a thick interval from -0.5 to 0.6 around the "
       "origin carries the label neither zero nor invertible on its right.")


@figure("f10-intl-opening", size=(FULL * 0.9, 2.2), alt=ALT)
def opening(c):
    c.view(-2.6, 2.9, -2.2, 2.3)
    c.axes(-2.0, 2.0, -1.9, 1.9, xlabel="t", ylabel="", xticks=(-2, -1, 1, 2), yticks=(), zero="")
    c.curve(np.array([(-1.9, -1.9), (1.9, 1.9)]))
    c.label((1.9, 1.9), "x", pos="right", color="accent")
    c.point((0, 0), color="accent")
    c.segment((U[0], -0.5), (U[1], -0.5), color="ink", width=2.2)
    c.text((1.25, -0.5), "$x$ invertible", pos="below", size="footnotesize")
    c.segment((V[0], -1.25), (V[1], -1.25), color="accent", width=2.2)
    c.text((V[1] + 0.1, -1.25), "neither zero nor invertible", pos="right", size="footnotesize")
