"""C13, Chapter 1, fig:mcin-rare-event. The relative root mean square error sqrt((1 - p)/(n p)) of the crude
estimator of p = P(Z > a) = erfc(a/sqrt 2)/2, on a log scale, for a in [0, 6] and n = 10^4, 10^6, 10^8, with a
dashed line at 0.1. Checked against the table of Section 1.5 at n = 10^6: 0.18 at a = 4, 1.87 at a = 5, 31.8 at
a = 6; P(Z > 5) = 2.86651572e-7."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import FULL, figure, style  # noqa: E402

import math  # noqa: E402

import numpy as np  # noqa: E402


def tail(a):
    return 0.5 * math.erfc(a / math.sqrt(2))


def rel(a, n):
    p = tail(a)
    return math.sqrt((1 - p) / (n * p))


assert abs(tail(5) - 2.86651572e-7) < 1e-15
assert abs(rel(4, 1e6) - 0.18) < 0.005 and abs(rel(5, 1e6) - 1.87) < 0.005 and abs(rel(6, 1e6) - 31.8) < 0.05
AS = np.linspace(0, 6, 121)
assert max(math.log10(rel(6, 10.0 ** 4)), 0) < 3
NS = [(4, "series1"), (6, "series2"), (8, "series3")]
CROSS = [min(a for a in AS if rel(a, 10.0 ** e) >= 0.1) for e, _ in NS]
assert all(abs(x - w) <= 0.06 for x, w in zip(CROSS, (2.3, 3.7, 4.8)))

ALT = ("A plot of the relative error on a log scale from 10 to the minus 4 to 10 to the 3 against a from 0 to 6. "
       "Three rising curves for n = 10 to the 4, 10 to the 6 and 10 to the 8, each one a factor of ten lower than "
       "the one before. A dashed line at 0.1 is crossed near a = 2.3, 3.7 and 4.8.")


@figure("c13-mcin-rare-event", size=(FULL, 3.4), aspect="auto", alt=ALT)
def draw(c):
    c.axes(0, 6, -4.5, 3, xlabel="a", ylabel=r"\text{relative error}", xticks=range(7), yticks=range(-4, 4),
           yticklabels=[f"10^{{{j}}}" for j in range(-4, 4)], origin=(0, -4.5), over=0.2)
    c.segment((0, -1), (6, -1), color="muted", width=style.CTRL, dash="dashed")
    for e, col in NS:
        pts = [(a, math.log10(rel(a, 10.0 ** e))) for a in AS]
        c.curve(pts, color=col)
        c.label(pts[-1], f"n = 10^{{{e}}}", pos="right", color=col, size="footnotesize")
