"""P2, Chapter 10, fig:ols-residual-plot (02-ols-model.md). A curve that a line misses and a parabola catches.

The data are set 2 of Anscombe's quartet (olskit). Panel (a) draws the data with the least squares line 3.00 + 0.50 x
and the least squares parabola. Panel (b) plots the residuals of the line against x: they form an arch. Panel (c)
plots the residuals of the parabola on the same scale: all of them are below 0.003 in size, so the points sit on 0.
The program checks these facts and prints the parabola.
"""

import numpy as np
from olskit import ANSCOMBE, fit, line_design

from mhb.figlib import FULL, figure, style

X, Y = (np.asarray(v, float) for v in ANSCOMBE[2])
B1, E1, _, _, _ = fit(line_design(X), Y)
Q = np.column_stack([np.ones_like(X), X, X ** 2])
B2, E2, _, _, _ = fit(Q, Y)
assert abs(B1[0] - 3.0) < 0.005 and abs(B1[1] - 0.5) < 0.005
assert np.abs(E2).max() < 0.003 and np.abs(E1).max() > 1.5
assert E1[np.argmin(X)] < -1 and E1[np.argmax(X)] < -0.5 and E1[X == 9][0] > 0.5
print(f"parabola {B2[0]:.4f} + {B2[1]:.4f} x + {B2[2]:.5f} x^2; line residuals {np.round(E1, 2)}")

ALT = ("Three panels. (a) Eleven points on an arch that rises and then flattens, with a straight line and a parabola; "
       "the parabola passes through every point. (b) The residuals of the line against x lie on an arch: negative at "
       "both ends and positive in the middle. (c) The residuals of the parabola all lie on the zero line.")


@figure("p2-ols-residual-plot", size=(FULL, 1.75), panels=3, share=False, aspect="auto", alt=ALT)
def residual_plot(a, b, c):
    a.axes(2, 15.5, 2, 10.5, xlabel="x", ylabel="y", xticks=[4, 8, 12], yticks=[4, 6, 8, 10], origin=(2, 2),
           zero="", over=0.6)
    a.segment((3, B1[0] + 3 * B1[1]), (15, B1[0] + 15 * B1[1]), color="ink", width=style.VECTOR)
    a.function(lambda t: B2[0] + B2[1] * t + B2[2] * t * t, 3.6, 15, color="accent", width=style.CURVE)
    for x, y in zip(X, Y):
        a.point((x, y), color="ink", r=1.4)
    a.caption = "data, line and parabola"
    for p, e, cap in ((b, E1, "residuals of the line"), (c, E2, "residuals of the parabola")):
        p.axes(2, 15.5, -2.2, 1.6, xlabel="x", ylabel="e", xticks=[4, 8, 12], yticks=[-2, -1, 1], origin=(2, 0),
               zero="", over=0.6)
        for x, r in zip(X, e):
            p.point((x, r), color="accent", r=1.4)
        p.caption = cap
