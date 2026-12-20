"""N7, Chapter 5, fig:omap-quadrature. The weights of the closed Newton-Cotes rules with 9 and 11 points on [0, 1],
beside the weights of the Gauss rules with the same numbers of points.

The Newton-Cotes weight w_j is the integral over [0, 1] of the Lagrange polynomial that is 1 at the node j/n and 0 at
the other nodes. The program computes these weights with exact fractions, checks the 9-point weights
989, 5888, -928, 10496, -4540, ... over 28350, the sums of |w_j|, 41142/28350 = 1.4512 for 9 points and about 3.0648
for 11 points, and that the rules are exact for the powers x^k with k <= n. The Gauss weights come from numpy on
[-1, 1] and are halved for [0, 1]; they are positive with the sum 1.
"""

from fractions import Fraction as Fr

import numpy as np

from mhb.figlib import FULL, figure


def newton_cotes(n):
    w = []
    for j in range(n + 1):
        p = [Fr(1)]
        for i in range(n + 1):
            if i == j:
                continue
            q = [Fr(0)] * (len(p) + 1)
            for k, c in enumerate(p):
                q[k + 1] += c * n / (j - i)
                q[k] -= c * i / (j - i)
            p = q
        w.append(sum(c / (k + 1) for k, c in enumerate(p)))
    return w


W9, W11 = newton_cotes(8), newton_cotes(10)
assert W9 == [Fr(c, 28350) for c in (989, 5888, -928, 10496, -4540, 10496, -928, 5888, 989)]
assert sum(abs(c) for c in W9) == Fr(41142, 28350)
assert abs(float(sum(abs(c) for c in W11)) - 3.0648) < 1e-4
for n, w in ((8, W9), (10, W11)):
    for k in range(n + 1):
        assert sum(c * Fr(j, n) ** k for j, c in enumerate(w)) == Fr(1, k + 1)


def gauss(m):
    x, w = np.polynomial.legendre.leggauss(m)
    return (x + 1) / 2, w / 2


for m in (9, 11):
    x, w = gauss(m)
    assert (w > 0).all() and abs(w.sum() - 1) < 1e-13

ALT = ("Two panels of stems. Left: the nine weights of the closed Newton-Cotes rule at the equally spaced nodes of the "
       "interval from 0 to 1, two of them negative, the one at the middle about -0.16, beside the nine positive Gauss "
       "weights at the Gauss nodes, all below 0.17. Right: the same for eleven points. The Newton-Cotes weights swing "
       "from about -0.44 to about 0.71, and the Gauss weights stay small and positive.")


def panel(c, w, m, ymin, ymax, ticks):
    n = len(w) - 1
    c.axes(0, 1.04, ymin, ymax, xlabel="x", ylabel="", xticks=[0.5, 1], yticks=ticks, over=0.1, zero="")
    c.segment((0, 0), (1.04, 0), color="muted", width=0.4)
    for j, v in enumerate(w):
        x = j / n
        c.segment((x, 0), (x, float(v)), color="series1", width=1.0)
        c.point((x, float(v)), r=1.4, color="series1")
    gx, gw = gauss(m)
    for x, v in zip(gx, gw):
        c.segment((float(x), 0), (float(x), float(v)), color="series2", width=0.6, dash="dashed")
        c.point((float(x), float(v)), r=1.2, color="series2", hollow=True)


@figure("n7-omap-quadrature", size=(FULL, 2.1), panels=2, share=False, aspect="auto", alt=ALT)
def quadrature(left, right):
    panel(left, W9, 9, -0.2, 0.42, [-0.1, 0.1, 0.2, 0.3])
    left.label((0.5, float(W9[4])), r"-\tfrac{454}{2835}", pos="right", size="scriptsize", color="series1", gap=3)
    left.caption = "9 points: Newton-Cotes (solid) and Gauss (dashed)"
    panel(right, W11, 11, -0.5, 0.78, [-0.4, 0.4])
    right.caption = "11 points"
