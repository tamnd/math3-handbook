"""C17, Chapter 2, fig:lcvf-minorants. Affine minorants, and a vertical line that separates a point.

(a) f(x) = x^2/2 + 1/2 with its tangents at a = -1, 1/2 and 2, the lines y = a x + (1 - a^2)/2, which lie below f.
(b) g(x) = 1/x on (0, infinity), +infinity elsewhere, and the point (-1/2, 0) outside the closure [0, infinity) of
its domain. The lines 2 sqrt(k) - k x touch g at x = 1/sqrt(k) and lie below it, by the inequality of the means;
at x = -1/2 they take the values 2 sqrt(k) + k/2, that is 2.5, 6 and 16 for k = 1, 4, 16. The program checks these
facts on a grid.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure


def f(x):
    return 0.5 * x * x + 0.5


def tangent(a):
    return lambda x: a * x + 0.5 * (1 - a * a)


TAN = (-1.0, 0.5, 2.0)
XS = np.linspace(-3, 3, 6001)
for a in TAN:
    assert all(f(x) >= tangent(a)(x) - 1e-12 for x in XS)
    assert abs(f(a) - tangent(a)(a)) < 1e-15
KS = (1, 4, 16)
VAL = [2 * math.sqrt(k) + k / 2 for k in KS]
assert VAL == [2.5, 6.0, 16.0]
YS = np.linspace(1e-3, 50, 50001)
for k in KS:
    assert all(1 / x >= 2 * math.sqrt(k) - k * x - 1e-9 for x in YS)
    assert abs(math.sqrt(k) - (2 * math.sqrt(k) - k / math.sqrt(k))) < 1e-12   # touches at 1/sqrt(k)
YMIN = -0.8
XEND = [(2 * math.sqrt(k) - YMIN) / k for k in KS]                              # where each line leaves the view

ALT = ("Two panels. (a) An upward parabola with its lowest point at height 1/2, and three straight lines that touch "
       "it from below at x = -1, 1/2 and 2. (b) The branch of 1/x to the right of the vertical axis, a dot at "
       "(-1/2, 0) on the left, a dashed vertical line between them, and three steep falling lines that touch the "
       "branch and pass above the dot at the heights 2.5, 6 and 16.")


@figure("c17-lcvf-minorants", size=(FULL, 2.5), panels=2, share=False, aspect="auto", alt=ALT)
def minorants(a, b):
    a.view(-3.0, 3.2, -2.4, 4.3)
    a.axes(-2.8, 2.8, -2.2, 4.0, xlabel="x", ylabel="", xticks=[1, 2], yticks=[1, 2, 3], bare=("0",))
    for t in TAN:
        lo, hi = max(-2.8, (-2.2 - 0.5 * (1 - t * t)) / t), min(2.8, (4.0 - 0.5 * (1 - t * t)) / t)
        lo, hi = min(lo, hi), max(lo, hi)
        a.function(tangent(t), max(lo, -2.8), min(hi, 2.8), n=2, color="ink", width=0.6)
        a.point((t, f(t)), color="accent", r=1.5)
    a.function(f, -2.6, 2.6, ymax=4.0)
    a.label((-1.8, f(-1.95)), r"\tfrac12 x^2 + \tfrac12", pos="right", color="accent", size="footnotesize")
    a.caption = r"three affine minorants of $\frac12 x^2 + \frac12$"
    b.view(-2.0, 3.4, -2.6, 18.6)
    b.axes(-1.2, 3.0, YMIN, 17.5, xlabel="x", ylabel="", xticks=(), yticks=(), bare=("0",))
    b.segment((-0.25, YMIN), (-0.25, 17.5), color="muted", width=0.5, dash="dashed")
    for k, xe in zip(KS, XEND):
        b.function(lambda x, k=k: 2 * math.sqrt(k) - k * x, -0.5, min(xe, 3.0), n=2, color="ink", width=0.6)
    b.function(lambda x: 1 / x, 1 / 17.5, 3.0, n=400, color="accent")
    for v in VAL:
        b.point((-0.5, v), r=1.4)
        b.label((-0.5, v), f"{v:g}", pos="left", size="footnotesize")
    b.point((-0.5, 0), color="accent", r=1.8)
    b.label((-0.5, 0), r"(-\tfrac12, 0)", pos="below left", size="footnotesize")
    b.label((2.2, 1 / 2.2), "1/x", pos="above", color="accent", size="footnotesize")
    b.caption = r"the point $(-\frac12, 0)$ and $1/x$"
