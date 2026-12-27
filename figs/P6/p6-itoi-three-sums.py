"""P6, Chapter 2, fig:itoi-three-sums. The left, middle and right sums for int B dB on one path.

(a) The path of ex:itoi-three-sums: 2000 steps on [0, 1] from SplitMix64 with the seed 2026, the path of the Go test
TestSumIdentities. (b) The three sums for the divisors n of 1000 from 10 on, against log10 n, with the limits
(B_1^2 - 1)/2, B_1^2/2 and (B_1^2 + 1)/2. The program checks the sums of the table of the example.
"""

import math

import numpy as np
from mhb.figlib import FULL, figure

from _itoi import SplitMix, sums, thin

B = SplitMix(2026).path(2000, 1.0)
T = np.linspace(0, 1, 2001)
B1 = float(B[-1])
LIM = ((B1 ** 2 - 1) / 2, B1 ** 2 / 2, (B1 ** 2 + 1) / 2)
NS = [n for n in range(10, 1001) if 1000 % n == 0]
S = {n: sums(B, n) for n in NS}

assert NS == [10, 20, 25, 40, 50, 100, 125, 200, 250, 500, 1000]
assert [round(x, 4) for x in LIM] == [-0.4986, 0.0014, 0.5014]
assert [round(x, 4) for x in S[10]] == [-0.2737, -0.0719, 0.2764]
assert [round(x, 4) for x in S[100]] == [-0.3900, -0.0779, 0.3927]
assert [round(x, 4) for x in S[1000]] == [-0.4802, 0.0216, 0.4829]
for n in NS:
    left, mid, right = S[n]
    assert abs(right - left - float(np.sum(np.diff(B[:: 2000 // n]) ** 2))) < 1e-9
assert -1.2 < B.min() and B.max() < 1.2

ALT = ("Two panels. The first one shows a ragged Brownian path on the interval from 0 to 1 that stays mostly above "
       "0, rises to about 0.7 near the middle and ends near 0. The second one shows three rows of dots, joined by "
       "lines, against the number of intervals on a logarithmic scale from 10 to 1000: the right sums start near "
       "0.28, dip to about 0.23 at 20 intervals, jump to about 0.47 at 25 intervals and then stay between about 0.39 "
       "and 0.48, below the dashed line at 0.5; the left sums are the mirror image of the right sums in the level 0, "
       "so from 25 intervals on they stay between about -0.48 and -0.39, above the dashed line at -0.5; the middle "
       "sums stay near the dashed line at 0.")


@figure("p6-itoi-three-sums", size=(FULL, 2.2), panels=2, share=False, aspect="auto", alt=ALT)
def three_sums(a, b):
    a.axes(0, 1, -1.2, 1.2, xlabel="t", ylabel="B_t", xticks=[0.5, 1], yticks=[-1, 0, 1], over=0.08, origin=(0, -1.2),
           zero="")
    a.path([(0, 0), (1, 0)], color="muted", width=0.3)
    a.curve(thin(T, B, 320), color="series1", width=0.5)
    b.axes(1, 3, -0.6, 0.6, xlabel=r"\log_{10} n", ylabel="", xticks=[1, 2, 3], yticks=[-0.5, 0, 0.5], over=0.1,
           origin=(1, -0.6), zero="")
    names = ("L_n", "M_n", "R_n")
    for i, color in enumerate(("series1", "series2", "series3")):
        b.path([(1, LIM[i]), (3, LIM[i])], color=color, width=0.6, dash="dashed")
        pts = [(round(math.log10(n), 4), round(S[n][i], 4)) for n in NS]
        b.path(pts, color=color, width=0.5)
        for p in pts:
            b.point(p, color=color, r=1.3)
        b.label((3, LIM[i]), names[i], pos="right", color=color, size="footnotesize")
