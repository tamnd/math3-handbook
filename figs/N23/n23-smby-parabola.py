"""N23, Chapter 3, fig:smby-parabola. Smooth cutoff sums of 1 + 2 + 3 + ... and their parabolas.

S(N) = sum n eta(n/N) for eta_1 = (1 - x)^5, eta_2 = (1 - x^2)^5 and eta_3 = exp(1 - 1/(1 - x^2)) on [0, 1). The constants
C = integral of x eta(x) are 1/42, 1/12 and 0.2018263188. The program checks the constants with the midpoint rule, and the
limit -1/12 of S(N) - C N^2 at N = 100.
"""

import math

from mhb.figlib import FULL, figure

ETA = {1: lambda x: (1 - x) ** 5 if x < 1 else 0.0, 2: lambda x: (1 - x * x) ** 5 if x < 1 else 0.0,
       3: lambda x: math.exp(1 - 1 / (1 - x * x)) if x < 1 else 0.0}
C = {1: 1 / 42, 2: 1 / 12, 3: 0.201826318838}
COLORS = {1: "series1", 2: "series2", 3: "series3"}


def smooth(i, n):
    return math.fsum(k * ETA[i](k / n) for k in range(1, math.ceil(n)))


for _i in ETA:
    _m = 4000
    assert abs(math.fsum((j + 0.5) / _m * ETA[_i]((j + 0.5) / _m) for j in range(_m)) / _m - C[_i]) < 1e-7
    assert abs(smooth(_i, 100) - C[_i] * 1e4 + 1 / 12) < 1e-3
    assert abs(smooth(_i, 12) - C[_i] * 144 + 1 / 12) < 0.02

ALT = ("Left: three solid curves over N from 0 to 6 rise with different speed. Three dashed parabolas start in one dot a "
       "little below the origin, and each parabola soon meets one of the curves. Right: the three curves without the "
       "leading terms for N from 2 to 12. They come close to a dashed horizontal line at -1/12.")


@figure("n23-smby-parabola", size=(FULL, 2.4), aspect="auto", alt=ALT, panels=2, share=False)
def parabola(a, b):
    a.axes(0, 6, -0.6, 7.2, xlabel="N", ylabel="", xticks=[1, 2, 3, 4, 5, 6], yticks=[0, 2, 4, 6], over=0.25, zero="",
           origin=(0, -0.6))
    a.segment((0, 0), (6, 0), color="muted", width=0.5)
    for i in (3, 2, 1):
        a.curve([(k / 20, smooth(i, k / 20)) for k in range(1, 121)], color=COLORS[i], width=1.0)
        a.curve([(k / 20, C[i] * (k / 20) ** 2 - 1 / 12) for k in range(121)], color="ink", width=0.7, dash="dashed")
        a.label((6, smooth(i, 6)), rf"\eta_{i}", pos="right", size="scriptsize", color=COLORS[i], gap=3)
    a.point((0, -1 / 12), color="ink", r=2.0)
    a.text((3, 7.2), "(a)", size="footnotesize")
    diff = {i: [(k / 20, smooth(i, k / 20) - C[i] * (k / 20) ** 2) for k in range(40, 241)] for i in ETA}
    lo, hi = min(y for p in diff.values() for _, y in p), max(y for p in diff.values() for _, y in p)
    assert -0.145 < lo < hi < -0.02
    b.axes(1.5, 12, -0.15, 0.0, xlabel="N", ylabel="", xticks=[2, 4, 6, 8, 10, 12], yticks=[-1 / 12, 0],
           yticklabels=[r"-\tfrac1{12}", "0"], over=0.004, zero="", origin=(1.5, -0.15))
    b.segment((1.5, -1 / 12), (12, -1 / 12), color="muted", width=0.9, dash="dashed")
    for i in ETA:
        b.curve(diff[i], color=COLORS[i], width=1.0)
    b.text((7, 0.0), "(b)", size="footnotesize")
