"""P2, Chapter 10, fig:ols-hat-value (06-ols-diagnostics.md). A point with a large hat value, on the line and off it.

The data are Anscombe's set 1 (olskit), with the line 3.00 + 0.50 x, and a twelfth point at x = 24, far from the
others. With 12 points, h = 1/12 + (24 - 10.25)^2 / 316.25 = 0.681 for the new point. Panel (a): the new point is
(24, 15), on the old line; the new fit equals the old one to three decimals and its Cook's distance is 0. Panel (b):
the new point is (24, 6); the fit turns to 6.26 + 0.109 x, its residual is small for its position, and its Cook's
distance is 6.97. The program checks these values.
"""

import numpy as np
from olskit import ANSCOMBE, fit, line_design

from mhb.figlib import FULL, figure, style

X1, Y1 = ANSCOMBE[1]
B0 = fit(line_design(X1), Y1)[0]
CASES = []
for y12 in (15.0, 6.0):
    x, y = list(X1) + [24.0], list(Y1) + [y12]
    b, e, h, s2, d = fit(line_design(x), y)
    CASES.append((y12, b, h[-1], d[-1]))
for _, b, h, _ in CASES:
    assert abs(h - (1 / 12 + (24 - 10.25) ** 2 / 316.25)) < 1e-12 and abs(h - 0.6812) < 1e-4
assert np.allclose(CASES[0][1], B0, atol=1e-3) and abs(CASES[0][3]) < 1e-3
assert np.allclose(CASES[1][1], [6.2618, 0.1087], atol=1e-4) and abs(CASES[1][3] - 6.97) < 0.01

ALT = ("Two scatter plots of the same eleven points with a dashed line, plus a twelfth point far to the right at x equal "
       "to 24. (a) The new point lies on the dashed line, and the solid fit with it is the same line. (b) The new point "
       "lies far below the dashed line, and the solid fit with it is pulled down to an almost flat line that passes "
       "near it.")


@figure("p2-ols-hat-value", size=(FULL, 1.9), panels=2, share=True, aspect="auto", alt=ALT)
def hat_value(*panels):
    for p, (y12, b, h, d) in zip(panels, CASES):
        p.axes(0, 26, 0, 16, xlabel="x", ylabel="y", xticks=[5, 10, 15, 20, 25], yticks=[5, 10, 15], over=0.6)
        p.segment((2, B0[0] + 2 * B0[1]), (26, B0[0] + 26 * B0[1]), color="muted", width=style.CONSTR, dash="dashed")
        p.segment((2, b[0] + 2 * b[1]), (26, b[0] + 26 * b[1]), color="accent", width=style.CURVE)
        for u, v in zip(X1, Y1):
            p.point((u, v), color="ink", r=1.3)
        p.point((24, y12), color="accent", hollow=True, r=3.0)
        p.point((24, y12), color="ink", r=1.3)
        p.label((24, y12), rf"h = {h:.2f}", pos="above left" if y12 > 10 else "above", size="scriptsize")
    panels[0].caption = "on the line: $D = 0$"
    panels[1].caption = f"off the line: $D = {CASES[1][3]:.2f}$"
