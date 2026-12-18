"""N6, Chapter 8, fig:lsp-translates. Translates of fast sines.

s_k(x) = sin(2 pi k x) on [0, 1] and 0 elsewhere. The curves are D_k(h) = ||tau_h s_k - s_k||_1 for h in [0, 1/2] and
k = 1, 2, 4 (series1 to series3), computed by the midpoint rule on [-h, 1] with 3000 points. Each D_k starts at 0
and reaches 4/pi at h = 1/(2k).

The program checks D_k(0) = 0, D_k(1/(2k)) = 4/pi and D_k <= 4/pi + 0.01 on the grid.
"""

import math

from mhb.figlib import FULL, figure

KS = [1, 2, 4]
COLOURS = ["series1", "series2", "series3"]
DASH = ["solid", "dashed", "dotted"]


def D(k, h, n=3000):
    a = -h
    w = (1 - a) / n
    tot = 0.0
    for i in range(n):
        x = a + (i + 0.5) * w
        t = math.sin(2 * math.pi * k * (x + h)) if 0 <= x + h <= 1 else 0.0
        s = math.sin(2 * math.pi * k * x) if 0 <= x <= 1 else 0.0
        tot += abs(t - s)
    return tot * w


HS = [j / 240 for j in range(121)]
CURVES = []
for k in KS:
    vals = [D(k, h) for h in HS]
    assert vals[0] < 1e-12
    assert abs(D(k, 1 / (2 * k)) - 4 / math.pi) < 2e-3
    assert max(vals) <= 4 / math.pi + 0.01
    CURVES.append(list(zip(HS, vals)))

ALT = ("Three curves over h from 0 to 1/2, each starting at 0. The curve for k = 1 rises steadily to about 1.27 at "
       "h = 1/2. The curve for k = 2 rises to 1.27 at h = 1/4 and falls back. The curve for k = 4 rises to 1.27 at "
       "h = 1/8, falls, and rises to 1.27 again at h = 3/8.")


@figure("n6-lsp-translates", size=(FULL * 0.85, 1.9), aspect="auto", alt=ALT)
def translates(c):
    c.axes(0, 0.52, 0, 1.55, xlabel="h", ylabel="", xticks=[0.125, 0.25, 0.5], xticklabels=["1/8", "1/4", "1/2"],
           yticks=[4 / math.pi], yticklabels=[r"4/\pi"], over=0.02)
    for i, k in enumerate(KS):
        c.path(CURVES[i], color=COLOURS[i], width=1.0, dash=DASH[i])
        c.label((1 / (2 * k), 4 / math.pi), f"k = {k}", pos="above", size="scriptsize", color=COLOURS[i], gap=2)
