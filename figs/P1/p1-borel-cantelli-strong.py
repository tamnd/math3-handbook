"""P1, Chapter 10, fig:lln-borel-cantelli. The events |S_n / n - 1/2| > 0.02 in one run, and the bounds of the proof.

Panel (a): one run of 10000 tosses of a fair coin, drawn with a fixed seed. The fraction of heads against log10 n,
with the band 1/2 +- 0.02, and a tick under the axis at each n where the fraction is outside the band. The program
checks that the last such n is 1511 and that there are 931 of them. Panel (b): two bounds for
P(|S_n / n - 1/2| > 0.02) against log10 n, on a log scale: Chebyshev's sigma^2 / (n eps^2) = 625 / n, and the bound
3K / (eps^4 n^2) of the proof of thm:strong-law-fourth-moment with K = E[(X - 1/2)^4] = 1/16. The program checks
that the two bounds cross at n = 1875 and that the second is below 1 from n = 1083 on. The sum of the second bound
over n is finite, and the sum of the first is infinite.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure, style

N, EPS, K = 10000, 0.02, 1 / 16
rng = np.random.default_rng(1909)
n = np.arange(1, N + 1)
FRAC = np.cumsum(rng.random(N) < 0.5) / n
OUT = np.nonzero(np.abs(FRAC - 0.5) > EPS)[0] + 1
assert OUT[-1] == 1511 and len(OUT) == 931
C2 = 3 * K / EPS ** 4
assert abs(C2 / 625 - 1875) < 1e-9
assert C2 / 1082 ** 2 > 1 > C2 / 1083 ** 2
IDX = np.unique(np.round(np.logspace(0, 4, 700)).astype(int)) - 1

ALT = ("Two panels. (a) A wiggly curve against the logarithm of n from 1 to 10000 that settles in a thin band "
       "around one half. Short marks under the axis show the times when the curve is outside the band: many at the "
       "start, and none after about 1500. (b) Two falling lines on a logarithmic scale against n from 300 to 10000: "
       "a grey line that falls slowly and a dark line that falls twice as fast and crosses it near n = 1875.")


@figure("p1-borel-cantelli-strong", size=(FULL, 2.4), panels=2, share=False, aspect="auto", alt=ALT)
def borel_cantelli_strong(a, b):
    a.axes(0, 4, 0.3, 0.7, xlabel=r"\log_{10} n", ylabel="", xticks=[0, 1, 2, 3, 4], yticks=[0.4, 0.5, 0.6],
           origin=(0, 0.3), zero="", over=0.08, halo=True)
    a.region([(0, 0.5 - EPS), (4, 0.5 - EPS), (4, 0.5 + EPS), (0, 0.5 + EPS)], color="muted", k=0.8)
    x = np.log10(IDX + 1)
    keep = np.abs(FRAC[IDX] - 0.5) <= 0.2
    a.curve(list(zip(x[keep], FRAC[IDX][keep])), color="ink", width=style.VECTOR)
    for m in OUT:
        if m >= 10:
            a.segment((math.log10(m), 0.235), (math.log10(m), 0.255), color="accent", width=style.CONSTR)
    a.label((math.log10(OUT[-1]), 0.235), "N", pos="below", size="scriptsize", color="accent")
    a.caption = "one run"
    b.axes(2.5, 4, -3, 0.5, xlabel=r"\log_{10} n", ylabel="", xticks=[3, 4], yticks=[-3, -2, -1, 0],
           yticklabels=["10^{-3}", "10^{-2}", "10^{-1}", "1"], origin=(2.5, -3), zero="", over=0.05, halo=True)
    b.function(lambda t: math.log10(625) - t, 2.5, 4, color="muted", width=style.VECTOR)
    b.function(lambda t: math.log10(C2) - 2 * t, 2.95, 4, color="accent", width=style.CURVE)
    b.segment((math.log10(1875), -3), (math.log10(1875), math.log10(625 / 1875)), color="muted",
              width=style.CONSTR, dash="dotted")
    b.label((3.75, math.log10(625) - 3.75), r"625/n", pos="above", size="scriptsize", color="muted", halo=True)
    b.label((3.6, math.log10(C2) - 7.2), r"3K/(\varepsilon^4 n^2)", pos="below left", size="scriptsize",
            color="accent", halo=True)
    b.caption = "two bounds"
