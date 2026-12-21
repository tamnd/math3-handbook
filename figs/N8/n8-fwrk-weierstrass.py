"""N8, Chapter 4, fig:fwrk-weierstrass. The Weierstrass function with a = 1/2, b = 3 and two zooms.

W(x) = sum_{k=0}^{14} 2^{-k} cos(3^k pi x). Panel (a) is [-1, 1]. The box of panel (b) is [0.3 - 1/9, 0.3 + 1/9] times
the range of W there, and the box of panel (c) is [0.3 - 1/81, 0.3 + 1/81] times the range there. The program computes
the ranges on 200001 points of each interval: their heights are 1.516 and 0.427, against 4.000 on [-1, 1], and the next
zoom, of width 2/729, has height 0.112. The ratios 2.64, 3.55 and 3.81 approach 4, as the relation
W(x) = cos(pi x) + W(3x)/2 of the infinite series predicts.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

PI = math.pi
X0 = 0.3


def W(x):
    return sum(2.0 ** -k * np.cos(3 ** k * PI * x) for k in range(15))


def box(half):
    x = np.linspace(X0 - half, X0 + half, 200001)
    w = W(x)
    return X0 - half, X0 + half, float(w.min()), float(w.max())


B1, B2, B3 = box(1 / 9), box(1 / 81), box(1 / 729)
x = np.linspace(-1, 1, 200001)
FULLBOX = (-1.0, 1.0, float(W(x).min()), float(W(x).max()))
HEIGHTS = [b[3] - b[2] for b in (FULLBOX, B1, B2, B3)]
assert [round(h, 3) for h in HEIGHTS] == [4.000, 1.516, 0.427, 0.112]
assert [round(HEIGHTS[i] / HEIGHTS[i + 1], 2) for i in range(3)] == [2.64, 3.55, 3.81]
assert FULLBOX[2] <= B1[2] and B1[3] <= FULLBOX[3] and B1[2] <= B2[2] and B2[3] <= B1[3]

ALT = ("Three panels of a jagged graph. Left: the Weierstrass function on the interval from -1 to 1, between -2 and "
       "2, with a small box marked around x = 0.3. Middle: the graph inside that box, of width 2/9 and height 1.516, "
       "as rough as the whole, with a smaller box marked. Right: the graph inside the smaller box, of width 2/81 and "
       "height 0.427, again as rough.")


def draw(c, b, n, inner=None, ticks=()):
    x0, x1, y0, y1 = b
    pad = 0.06 * (y1 - y0)
    c.view(x0, x1, y0 - pad, y1 + pad)
    xs = np.linspace(x0, x1, n)
    c.path(np.stack([xs, W(xs)], axis=1), color="accent", width=0.4)
    c.polygon([(x0, y0 - pad), (x1, y0 - pad), (x1, y1 + pad), (x0, y1 + pad)], color="muted", width=0.4)
    if inner:
        a0, a1, b0, b1 = inner
        c.polygon([(a0, b0), (a1, b0), (a1, b1), (a0, b1)], color="ink", width=0.6)
    for t, text in ticks:
        c.tick((t, y0 - pad), (0, 1))
        c.label((t, y0 - pad), text, pos="below", size="scriptsize", gap=2)


@figure("n8-fwrk-weierstrass", size=(FULL, 1.8), panels=3, share=False, aspect="auto", alt=ALT)
def weierstrass(a, b, c):
    draw(a, FULLBOX, 6000, B1, ((-1, "-1"), (X0, "0.3"), (1, "1")))
    a.caption = r"$[-1, 1]$"
    draw(b, B1, 6000, B2, ((X0, "0.3"),))
    b.caption = r"$|x - 0.3| \le \tfrac19$"
    draw(c, B2, 6000, None, ((X0, "0.3"),))
    c.caption = r"$|x - 0.3| \le \tfrac{1}{81}$"
