"""P7, Chapter 3, fig:unbi-ellipses. The ellipses z' I z <= 1 for the information matrix of the gamma law with b = 1 and
a = 1, 2, 5. The program checks that the largest first coordinate is the root of the first entry of the inverse matrix.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

V1 = math.pi**2 / 6
CASES = [(a, V1 - sum(1 / j**2 for j in range(1, a))) for a in (1, 2, 5)]
WIDE_, THIN, CURVES = [], [], []
for a, v in CASES:
    info = np.array([[v, 1.0], [1.0, a]])
    low = np.linalg.cholesky(np.linalg.inv(info))
    t = np.linspace(0, 2 * math.pi, 241)
    z = low @ np.array([np.cos(t), np.sin(t)])
    CURVES.append([(float(x), float(y)) for x, y in z.T])
    WIDE_.append((v - 1 / a) ** -0.5)
    THIN.append(v**-0.5)
    assert abs(z[0].max() - WIDE_[-1]) < 1e-3
for got, want in zip(WIDE_ + THIN, (1.245, 2.627, 6.848, 0.780, 1.245, 2.126)):
    assert abs(got - want) < 6e-4

ALT = ("Three panels with the same axes. Each has an ellipse with the center 0 that leans from the upper left to the "
       "lower right, between two dashed vertical lines. For a = 1 the ellipse is narrow, with the lines at 1.2 and -1.2. "
       "For a = 2 they are at 2.6, and for a = 5 at 6.8, where the ellipse is long and flat. A thick segment on the "
       "horizontal axis inside each ellipse has the half-length 0.8, 1.2 and 2.1.")


@figure("p7-unbi-ellipses", size=(FULL, 1.7), panels=3, share=False, aspect="auto", alt=ALT)
def ellipses(a, b, c):
    for p, (shape, _), wide, thin, pts in zip((a, b, c), CASES, WIDE_, THIN, CURVES):
        p.region(pts, k=0.85, edge="accent", width=1.0)
        p.axes(-7.6, 8.2, -1.9, 1.9, xlabel="", ylabel="z_2", xticks=[-5, 5], yticks=[-1, 1], over=0.25, zero="",
               bare=("y1",))
        p.label((8.3, 0), "z_1", pos="above")
        p.label((0, 1), "1", pos="right", size="footnotesize")
        for s in (-wide, wide):
            p.segment((s, -1.9), (s, 1.9), color="ink", width=0.8, dash="dashed")
        p.segment((-thin, 0), (thin, 0), color="ink", width=2.4)
        p.caption = f"$a = {shape}$"
