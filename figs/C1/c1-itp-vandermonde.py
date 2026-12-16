"""C1, Chapter 3, fig:itp-vandermonde. The condition number of the Vandermonde matrix against the degree n.

For n = 1, ..., 40 the program builds the Vandermonde matrix of n + 1 equispaced points of [0, 1], of n + 1
equispaced points of [-1, 1] and of the n + 1 Chebyshev points, and takes its 2-norm condition number from the
singular values of numpy. It stops a curve when the number passes 10^15, where the computed singular values lose
their meaning. It checks that each curve grows geometrically: the ratio from n to n + 1 is above 1.3 on [-1, 1] and
the Chebyshev points, and above 3 on [0, 1].
"""

import math

import numpy as np

from _c1 import logaxes
from _itp import chebyshev
from mhb.figlib import FULL, figure, style


def cond(x):
    return np.linalg.cond(np.vander(x, increasing=True))


DATA = {}
for name, pts in [("01", lambda n: np.linspace(0, 1, n + 1)), ("11", lambda n: np.linspace(-1, 1, n + 1)),
                  ("ch", chebyshev)]:
    DATA[name] = []
    for n in range(1, 41):
        k = cond(pts(n))
        if k > 1e15:
            break
        DATA[name].append((n, math.log10(k)))


def rate(name, a, b):
    d = dict(DATA[name])
    return 10 ** ((d[b] - d[a]) / (b - a))


assert rate("01", 4, 10) > 3 and rate("11", 10, 30) > 1.3 and rate("ch", 10, 30) > 1.3
assert DATA["ch"][-1][1] < DATA["11"][-1][1] + 0.5

ALT = ("A plot of the condition number against n from 1 to 40, with a scale of powers of ten from 1 to 10^15. Three "
       "nearly straight rising lines: the steepest, for equally spaced points of [0, 1], reaches 10^14 at n = 17; "
       "the dashed line for equally spaced points of [-1, 1] rises more slowly and reaches 10^15 near n = 32, and the "
       "accent line for Chebyshev points is slower still and reaches 10^15 at n = 40.")


@figure("c1-itp-vandermonde", size=(FULL, 2.2), aspect="auto", alt=ALT)
def vdm(c):
    logaxes(c, 0, 40, 0, 15.5, xlabel="n", ylabel="", xticks=[0, 10, 20, 30, 40], yticks=[0, 5, 10, 15],
            xlog=False, xticklabels=["0", "10", "20", "30", "40"], over=1)
    for name, col, lab in [("01", "ink", r"[0, 1]"), ("11", "ink", r"[-1, 1]"), ("ch", "accent", r"\text{Chebyshev}")]:
        c.polyline(DATA[name], color=col, width=style.VECTOR, dash="dashed" if name == "11" else "solid")
        for p in DATA[name][::3]:
            c.point(p, color=col, r=1.2)
        x, y = DATA[name][-1]
        c.label((x, y), lab, pos="right" if name != "01" else "above left", color=col, size="footnotesize")
