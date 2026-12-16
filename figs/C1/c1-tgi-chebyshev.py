"""C1, Chapter 5, fig:tgi-chebyshev. The map x = cos theta from equispaced angles to Chebyshev points.

The 9 angles theta_j = j pi/8, j = 0, ..., 8, on the upper half of the unit circle, and their projections
x_j = cos theta_j on [-1, 1], the Chebyshev points of Chapter 3 with n = 8. The program checks that the angles are
equispaced, that the points cluster near +-1 (the gap at the end is 1 - cos(pi/8) = 0.076 against 0.39 in the
middle), and that the reflection theta -> 2 pi - theta gives the even sequence of length 16 of Section 5.6.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure, style

n = 8
TH = np.pi * np.arange(n + 1) / n
XS = np.cos(TH)
assert abs((1 - XS[1]) - 0.0761) < 1e-4 and abs((XS[3] - XS[5]) / 2 - 0.3827) < 1e-4
G = np.concatenate([XS, XS[1:n][::-1]])
assert np.allclose(G, np.cos(2 * np.pi * np.arange(2 * n) / (2 * n)))

ALT = ("The upper half of the unit circle over the interval from -1 to 1. Nine dots on the arc are spaced at equal "
       "angles of pi/8. From each dot a dashed vertical line drops to a dot on the interval, in the accent colour. "
       "The dots on the interval are close together near -1 and 1 and far apart near 0.")


@figure("c1-tgi-chebyshev", size=(FULL, 2.2), aspect="equal", alt=ALT)
def chebyshev(c):
    c.segment((-1.15, 0), (1.15, 0), color="ink", width=style.AXIS)
    c.arc((0, 0), 1.0, 0, 180, color="muted", width=style.CONSTR)
    for t, x in zip(TH, XS):
        c.segment((x, math.sin(t)), (x, 0), color="muted", width=style.CONSTR, dash="dashed")
        c.segment((0, 0), (x, math.sin(t)), color="light", width=style.CONSTR)
        c.point((x, math.sin(t)), r=1.5)
        c.point((x, 0), r=1.6, color="accent")
    c.label((-1, 0), "-1", pos="below", size="footnotesize", gap=4)
    c.label((1, 0), "1", pos="below", size="footnotesize", gap=4)
    c.label((0, 0), "0", pos="below", size="footnotesize", gap=4)
    c.arc((0, 0), 0.22, 0, 22.5, color="ink", width=style.CTRL)
    c.label((0.26 * math.cos(math.pi / 16), 0.26 * math.sin(math.pi / 16)), r"\pi/8", pos="right",
            size="scriptsize", gap=1)
