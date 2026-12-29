"""C17, Chapter 11, fig:scbr-ruler. The unit intervals of -log x at the points x = 2^k.

For phi(x) = -log x the local norm is |h| / x, so {y : |y - x| / x < 1} = (0, 2x). The program checks this on a grid
of y for each x = 2^k, k = -2, ..., 2, and that each interval has the local length 2 (radius 1) at its centre.
"""

import numpy as np

from mhb.figlib import figure

XS = [2.0**k for k in range(-2, 3)]
for x in XS:
    ys = np.linspace(-1, 10, 2201)
    inside = np.abs(ys - x) / x < 1
    assert np.array_equal(inside, (ys > 0) & (ys < 2 * x))
    assert abs((2 * x - 0) / x - 2) < 1e-12

ALT = ("A horizontal axis from 0 to 8.5, marked at 1, 2, 4 and 8. Above it five horizontal bars are stacked, one for "
       "each of the points x = 1/4, 1/2, 1, 2 and 4. Each bar starts at 0 and ends at 2x, with hollow dots at both "
       "ends, and a filled dot at its centre x. The bars double in length from the bottom to the top, and none of "
       "them reaches past 0 to the left.")


@figure("c17-scbr-ruler", size=(4.2, 1.9), aspect="auto", alt=ALT)
def ruler(a):
    a.view(-0.6, 9.2, -0.7, 5.6)
    a.path([(0, 0), (8.9, 0)], color="ink", width=0.5, arrow="->")
    a.label((8.9, 0), "y", pos="right", gap=2)
    for t in (1, 2, 4, 8):
        a.tick((t, 0), (0, 1))
        a.label((t, 0), str(t), pos="below", size="footnotesize", gap=2.6)
    for i, x in enumerate(XS):
        h = 0.95 * (i + 1)
        a.segment((0, h), (2 * x, h), color="accent", width=1.2)
        a.point((0, h), color="accent", hollow=True)
        a.point((2 * x, h), color="accent", hollow=True)
        a.point((x, h), color="ink")
        lab = {0.25: r"x = \tfrac14", 0.5: r"x = \tfrac12"}.get(x, f"x = {int(x)}")
        a.label((2 * x, h), lab, pos="right", gap=5, size="small")
