"""P4, Chapter 7, fig:renw-blackwell. Blackwell's theorem for a die and for gamma gaps.

Panel (a) shows u_n for the sum of dice, from the recursion u_n = (u_(n-1) + ... + u_(n-6)) / 6. Panel (b) shows
U(t + 1) - U(t) for gamma gaps with shape 8 and rate 4, from the renewal equation on a grid with the step 0.01. The
program checks the limits 2/7 and 1/2, and checks the grid against the sum of the distribution functions of S_n.
"""

import math

import numpy as np
from _renw import renewal_function

from mhb.figlib import FULL, figure

U = [1.0]
for n in range(1, 41):
    U.append(sum(U[max(0, n - 6):n]) / 6)
assert abs(U[40] - 2 / 7) < 1e-4 and max(U[1:]) == U[6]

H, END = 0.01, 12
G = renewal_function(lambda s: 4.0 ** 8 * s ** 7 * np.exp(-4 * s) / math.factorial(7), H, int((END + 1) / H))


def gamma_cdf(k, x):
    return 1 - sum(math.exp(-x + j * math.log(x) - math.lgamma(j + 1)) for j in range(k))


for t in (1, 3, 10):
    assert abs(G[round(t / H)] - sum(gamma_cdf(8 * m, 4 * t) for m in range(1, 40))) < 1e-4
W = [(i * H, float(G[i + 100] - G[i])) for i in range(0, int(END / H) + 1, 5)]
assert abs(W[-1][1] - 0.5) < 0.002

ALT = ("Panel a shows dots for the squares 1 to 25. They rise from 0.17 to 0.36 at the square 6, fall to 0.25 at the "
       "square 7, and settle at the dashed level 2/7. Panel b shows a curve that rises from 0.05 to a peak near 0.57 "
       "at the time 1.4, falls a little below the dashed level one half, and stays close to it after that.")


@figure("p4-renw-blackwell", size=(FULL, 2.0), panels=2, share=False, aspect="auto", alt=ALT)
def blackwell(a, b):
    a.axes(0, 25, 0, 0.4, xlabel="n", ylabel="u_n", xticks=[6, 12, 18, 24], yticks=[2 / 7],
           yticklabels=[r"\frac27"], over=0.02)
    a.path([(0, 2 / 7), (25, 2 / 7)], color="muted", width=0.7, dash="dashed")
    for n in range(1, 26):
        a.path([(n, 0), (n, U[n])], color="series1", width=0.4)
        a.point((n, U[n]), color="series1", r=1.4)
    a.caption = "the sums of a die"
    top = max(y for _, y in W)
    b.axes(0, END, 0, 0.8, xlabel="t", ylabel=r"U(t+1) - U(t)", xticks=[2, 4, 6, 8, 10, 12], yticks=[0.5],
           yticklabels=[r"\frac12"], over=0.04)
    assert 0.57 < top < 0.58
    b.path([(0, 0.5), (END, 0.5)], color="muted", width=0.7, dash="dashed")
    b.curve(W, color="series1", width=1.0)
    b.caption = "gamma gaps"
