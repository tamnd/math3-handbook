"""C4, Chapter 10, fig:prox-huber. The Moreau envelopes of |x| are Huber functions.

The Moreau envelope M_lambda(v) = min_x (|x| + (x - v)^2/(2 lambda)) of |x| equals v^2/(2 lambda) for |v| <= lambda and
|v| - lambda/2 for |v| >= lambda (prop:prox-huber). The program computes the minimum on a grid for lambda = 1/2, 1 and
2, checks it against the formula as TestProxByGrid does, checks that the envelope lies below |x| by at most lambda/2,
and checks that its slope (v - S_lambda(v))/lambda is a clipped line with values in [-1, 1] (thm:prox-moreau-smooth)."""

import numpy as np

from mhb.figlib import WIDE, figure

LAMS = (0.5, 1.0, 2.0)


def huber(v, lam):
    return v * v / (2 * lam) if abs(v) <= lam else abs(v) - lam / 2


def soft(v, lam):
    return float(np.sign(v) * max(abs(v) - lam, 0.0))


GRID = np.linspace(-6, 6, 120001)
for lam in LAMS:
    for v in np.linspace(-3, 3, 61):
        m = float(np.min(np.abs(GRID) + (GRID - v) ** 2 / (2 * lam)))
        assert abs(m - huber(v, lam)) < 1e-7
        assert 0 <= abs(v) - huber(v, lam) <= lam / 2 + 1e-12
        g = (v - soft(v, lam)) / lam
        assert abs(g - max(-1.0, min(1.0, v / lam))) < 1e-12

ALT = ("A plot of |v| for v from -3 to 3, a V with its tip at the origin, and three smooth curves below it, the "
       "envelopes for lambda = 1/2, 1 and 2. Each envelope is a parabola near the origin, on [-lambda, lambda], and "
       "a line parallel to the V outside, lambda/2 below it; a dot marks the joint at v = lambda. The envelope for "
       "lambda = 2 is lowest and flattest at the origin.")


@figure("c4-prox-huber", size=(WIDE, 2.3), alt=ALT)
def envelopes(c):
    c.view(-3.4, 4.4, -0.45, 3.4)
    c.axes(-3.2, 3.2, 0, 3.0, xlabel="v", ylabel="", xticks=[-3, -2, -1, 1, 2, 3], yticks=[1, 2, 3], over=0.2)
    c.function(abs, -3.2, 3.2, color="ink", width=1.0)
    for lam, col in zip(LAMS, ("series1", "series2", "series3")):
        c.function(lambda v, lam=lam: huber(v, lam), -3.2, 3.2, color=col, width=1.1)
        c.point((lam, lam / 2), color=col, r=1.3)
    c.label((3.2, 3.2), r"|v|", pos="right", size="footnotesize")
    names = (r"\lambda = 1/2", r"\lambda = 1", r"\lambda = 2")
    for lam, text, col in zip(LAMS, names, ("series1", "series2", "series3")):
        c.label((3.2, huber(3.2, lam)), text, pos="right", color=col, size="footnotesize")
