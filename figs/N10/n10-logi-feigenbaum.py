"""N10, Chapter 7, fig:logi-feigenbaum. The gaps of the superstable parameters of the logistic family and their
ratios.

The superstable parameters s_0 = 2, s_1 = 1 + sqrt 5, s_2, ..., s_9 come from Newton's method on f^(2^n)(1/2) = 1/2,
as alg:logi-superstable does. (a) The gaps g_n = s_n - s_(n-1) on a logarithmic scale fall on a line. (b) The ratios
g_n / g_(n+1) tend to delta = 4.6692016. The program checks s_2 and s_3 against their known values, that the gaps
decrease, and that the last ratio is within 1e-4 of delta.
"""

import math

from logikit import superstable

from mhb.figlib import FULL, figure

DELTA = 4.669201609102990
S = superstable(9)
assert abs(S[2] - 3.4985616993277) < 1e-10 and abs(S[3] - 3.5546408627688) < 1e-10
G = [S[n] - S[n - 1] for n in range(1, len(S))]          # G[n - 1] = g_n
assert all(b < a for a, b in zip(G, G[1:]))
R = [G[k] / G[k + 1] for k in range(len(G) - 1)]          # R[k] = g_(k+1) / g_(k+2)
assert abs(R[-1] - DELTA) < 1e-4, R

ALT = ("Two plots against n. Left: the gaps between consecutive superstable parameters on a logarithmic scale, nine "
       "dots on a falling straight line from about 1 down to a few millionths. Right: the ratios of consecutive gaps, "
       "eight dots that start at 4.7 and level off on a dashed line at delta = 4.669.")


@figure("n10-logi-feigenbaum", size=(FULL, 2.2), panels=2, share=False, aspect="auto", alt=ALT)
def feigenbaum(a, b):
    n = len(G)
    pts = [(k + 1, math.log10(G[k])) for k in range(n)]
    a.view(0.2, n + 1.0, -6.4, 0.9)
    a.axes(0.5, n + 0.3, -6, 0.5, xlabel="n", ylabel="", xticks=[1, 3, 5, 7, 9], yticks=[0, -2, -4, -6],
           yticklabels=["1", "10^{-2}", "10^{-4}", "10^{-6}"], origin=(0.5, -6), zero="", over=0.25)
    a.path(pts, color="light", width=0.5)
    for p in pts:
        a.point(p, color="accent", r=1.6)
    a.caption = r"the gaps $s_n - s_{n-1}$"
    lo, hi = 4.5, 4.9
    rp = [(k + 1, R[k]) for k in range(len(R))]
    b.view(0.2, len(R) + 1.0, lo - 0.03, hi + 0.04)
    b.axes(0.5, len(R) + 0.3, lo, hi, xlabel="n", ylabel="", xticks=[1, 3, 5, 7], yticks=[4.6, DELTA, 4.8],
           yticklabels=["4.6", r"\delta", "4.8"], origin=(0.5, lo), zero="", over=0.02)
    b.helper((0.5, DELTA), (len(R) + 0.3, DELTA))
    for p in rp:
        b.point(p, color="accent", r=1.6)
    b.caption = r"the ratios $(s_n - s_{n-1})/(s_{n+1} - s_n)$"
