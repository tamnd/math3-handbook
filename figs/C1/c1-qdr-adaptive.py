"""C1, Chapter 6, fig:qdr-adaptive. The intervals chosen by adaptive Simpson for a function with a peak.

f(x) = 1/((x - 0.3)^2 + 10^-4) on [0, 1], with the tolerance 10^-6 times the integral, as the Go function
AdaptiveSimpson. The program checks that the relative error is below 1e-6, that 337 values of f are used on 84
intervals, and that the intervals near the peak are 500 times shorter than the longest one.
"""

import math

from _qdr import adaptive_simpson
from mhb.figlib import FULL, figure, style

EPS = 1e-4
S = math.sqrt(EPS)


def f(x):
    return 1 / ((x - 0.3) ** 2 + EPS)


I = (math.atan(0.7 / S) + math.atan(0.3 / S)) / S
R, CALLS, IV = adaptive_simpson(f, 0, 1, 1e-6 * I)
assert abs(R - I) / I < 1e-6 and CALLS == 337 and len(IV) == 84
W = [b - a for a, b in IV]
assert max(W) / min(W) == 512
XS = [k / 2000 for k in range(2001)]
TOP = 4.2  # the plot shows log10 f, from log10(1/0.49 ... ) to 4


ALT = ("Above, the graph of log10 f over [0, 1]: a sharp peak at x = 0.3 reaching 10^4, and low values near 1 "
       "elsewhere. Below, the 84 intervals of adaptive Simpson as short vertical ticks on a line: they are packed "
       "tightly around 0.3 and far apart elsewhere, the longest a quarter of the interval.")


@figure("c1-qdr-adaptive", size=(FULL, 2.0), aspect="auto", alt=ALT)
def adaptive(c):
    c.axes(0, 1, 0, TOP, xlabel="x", ylabel="", xticks=[0, 0.3, 1], yticks=[0, 2, 4],
           yticklabels=["1", "10^2", "10^4"], origin=(0, 0), zero="", over=0.03, grid=True)
    c.curve([(x, math.log10(f(x))) for x in XS], color="ink", width=style.CURVE)
    y0 = -1.1
    c.segment((0, y0), (1, y0), color="muted", width=style.CONSTR)
    ends = sorted({a for a, _ in IV} | {1.0})
    for e in ends:
        c.segment((e, y0 - 0.25), (e, y0 + 0.25), color="accent", width=style.CTRL)
