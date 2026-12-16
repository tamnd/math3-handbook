"""P2, Chapter 10, fig:ols-anscombe (06-ols-diagnostics.md). Anscombe's four data sets with their common line.

The data are those of olskit (Anscombe 1973, the data set anscombe of R). The program fits each set and checks that
all four lines are 3.00 + 0.50 x to two decimals and that R^2 = 0.67 to two decimals. In each panel the point with the
largest hat value h_ii times squared standardized residual is ringed: in (c) the point (13, 12.74) with Cook's
distance 1.39, in (d) the point (19, 12.5) with h = 1, which the line passes through. In (a) and (b) no point is
ringed, since the largest Cook's distances there (0.49 and 0.81) belong to no single odd point.
"""

import numpy as np
from olskit import ANSCOMBE, fit, line_design

from mhb.figlib import FULL, figure, style

FITS = {}
for k, (x, y) in ANSCOMBE.items():
    b, e, h, s2, d = fit(line_design(x), y)
    r2 = 1 - (e @ e) / np.sum((np.asarray(y) - np.mean(y)) ** 2)
    assert abs(b[0] - 3) < 0.005 and abs(b[1] - 0.5) < 0.005 and abs(r2 - 0.67) < 0.005
    FITS[k] = (b, h, d)
assert abs(FITS[3][2][2] - 1.393) < 1e-3 and abs(FITS[4][1][7] - 1) < 1e-12
assert abs(np.nanmax(FITS[1][2]) - 0.489) < 1e-3 and abs(np.nanmax(FITS[2][2]) - 0.808) < 1e-3
RING = {3: 2, 4: 7}

ALT = ("Four small scatter plots, each with the same rising line. (a) Points scattered round the line. (b) Points on a "
       "smooth arch. (c) Ten points on a straight line of smaller slope and one point far above it, ringed. (d) Ten "
       "points stacked at x equal to 8 and one point far to the right at x equal to 19, ringed.")


@figure("p2-ols-anscombe", size=(FULL, 1.55), panels=4, share=True, aspect="auto", alt=ALT)
def anscombe(*panels):
    for k, p in zip((1, 2, 3, 4), panels):
        x, y = ANSCOMBE[k]
        p.axes(2, 20, 2, 13.5, xlabel="x", ylabel="y", xticks=[5, 10, 15], yticks=[4, 8, 12], origin=(2, 2),
               zero="", over=0.8)
        p.segment((3, 4.5), (20, 13), color="accent", width=style.VECTOR)
        for i, (u, v) in enumerate(zip(x, y)):
            if RING.get(k) == i:
                p.point((u, v), color="accent", hollow=True, r=3.2)
            p.point((u, v), color="ink", r=1.3)
        p.caption = f"set {k}"
