"""P2, Chapter 8, fig:perm-ks (07-perm-ks.md). Lan's 12 waits against the exponential law with mean 1.

The steps are the empirical distribution function of Lan's waits (ex:boot-two-sample); the curve is F_0(x) = 1 -
e^{-x}. The largest gap is found at the data points, where F_n jumps: max over i of i/n - F_0(x_(i)) and F_0(x_(i))
- (i-1)/n. The program checks D_12 = 0.299 at x_(9) = 0.60, where F_n = 0.75 lies above F_0.
"""

import math

from mhb.figlib import FULL, figure, style

X = sorted([0.29, 2.66, 0.59, 0.11, 0.49, 0.02, 0.60, 0.21, 0.42, 0.05, 0.88, 1.09])
N = len(X)


def F0(x):
    return 1 - math.exp(-x)


GAPS = [(i / N - F0(x), x) for i, x in enumerate(X, 1)] + [(F0(x) - (i - 1) / N, x) for i, x in enumerate(X, 1)]
D, XD = max(GAPS)
assert abs(D - 0.2988) < 5e-4 and XD == 0.60

ALT = ("A staircase rising in 12 steps from 0 to 1 between x = 0.02 and x = 2.66, and a smooth curve 1 minus e to "
       "the minus x rising from 0 toward 1. The staircase climbs faster: most of Lan's waits are below 0.9. A "
       "vertical segment at x = 0.60 joins the curve, at 0.45, to the staircase, at 0.75: the largest gap, 0.299.")


@figure("p2-perm-ks", size=(FULL, 2.1), aspect="auto", alt=ALT)
def ks(a):
    a.axes(0, 3, 0, 1, xlabel="x", ylabel="", xticks=[0.5, 1, 1.5, 2, 2.5, 3], yticks=[0.25, 0.5, 0.75, 1],
           over=0.12)
    a.function(F0, 0, 3, color="ink", width=style.VECTOR)
    pts = [(0, 0)]
    for i, x in enumerate(X, 1):
        pts += [(x, (i - 1) / N), (x, i / N)]
    pts.append((3, 1))
    a.polyline(pts, color="accent", width=style.VECTOR)
    a.segment((XD, F0(XD)), (XD, 9 / N), color="ink", width=style.VECTOR, dash="dashed")
    a.label((XD, 0.67), r"D_{12} = 0.299", pos="right", size="scriptsize")
    a.label((2.2, F0(2.2)), r"F_0", pos="below right", size="scriptsize")
    a.label((1.5, 11 / N), r"F_{12}", pos="above", size="scriptsize")
