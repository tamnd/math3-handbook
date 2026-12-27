"""G16, Chapter 9, fig:jhol-conics. The real points of x y = eps in the chart z = 1, for four values of eps.

The program asserts that the points are the images u_eps(t) = [t^2 : eps : t] of real t, and that outside the square
with the half side 0.2 the last curve is within 0.05 of the two axes.
"""

import numpy as np

from mhb.figlib import figure

EPS, TOP = (1.0, 0.3, 0.1, 0.01), 2.0
CURVES = {}
for e in EPS:
    t = np.geomspace(e / TOP, TOP, 121)
    for s in (t, -t):
        x, y = s**2 / s, e / s
        assert np.allclose(x * y, e) and np.allclose(np.sort(x), np.sort(e / x))
        CURVES.setdefault(e, []).append(np.stack([x, y], axis=-1))
last = np.abs(CURVES[0.01][0])
assert np.all(last.min(axis=1)[last.max(axis=1) > 0.2] < 0.05 + 1e-9)

COL, DASH = ("series1", "series2", "series3", "series4"), ("solid", "dashed", "dash dot", "solid")
ALT = ("Two axes x and y and four hyperbolas, each with one branch at the upper right and one at the lower left. The "
       "hyperbola for 1 is the farthest from the origin, and the one for 0.01 is almost on the axes and turns close to "
       "the origin. At the upper left a list gives the four values with their colors and line patterns.")


@figure("g16-jhol-conics", size=(3.2, 2.9), alt=ALT)
def draw(c):
    c.axes(-TOP, TOP, -TOP, TOP, xlabel="x", ylabel="y", xticks=(), yticks=(), zero="", over=0.3)
    for i, e in enumerate(EPS):
        for pts in CURVES[e]:
            c.path(pts, color=COL[i], width=1.2, dash=DASH[i])
        y = 1.8 - 0.36 * i
        c.path([(-1.95, y), (-1.4, y)], color=COL[i], width=1.2, dash=DASH[i])
        c.label((-1.35, y), rf"\varepsilon = {e:g}", pos="right", color=COL[i], size="footnotesize")
    c.view(-2.1, 2.6, -2.1, 2.7)
