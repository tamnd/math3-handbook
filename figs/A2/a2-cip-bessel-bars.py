"""A2, Chapter 8, fig:cip-bessel-bars. Bessel's inequality for the sawtooth, and the equality in the limit.

The sawtooth f(x) = (pi - x)/2 of fig:cip-fourier-sums has |c_k|^2 = 1/(4k^2) for k != 0 and c_0 = 0, and
|f|^2 = (1/2 pi) int_0^{2 pi} (pi - x)^2/4 dx = pi^2/12. Panel (a) shows the bars |c_k|^2 for -8 <= k <= 8. Panel (b)
shows the sums of the bars over |k| <= N for N = 1, ..., 20: they stay below the line pi^2/12, as Bessel's inequality
says, and they approach it. The method: the program computes |f|^2 by numerical integration and checks it against
pi^2/12, checks that every partial sum is below it, and checks that the gap after N = 20 is below 0.025.
"""

import numpy as np

from mhb.figlib import FULL, figure, style, tint

xs = np.linspace(0, 2 * np.pi, 200001)
norm2 = np.trapezoid(((np.pi - xs) / 2) ** 2, xs) / (2 * np.pi)
assert abs(norm2 - np.pi ** 2 / 12) < 1e-8
c2 = lambda k: 0.0 if k == 0 else 1 / (4 * k * k)
sums = [sum(c2(k) for k in range(-N, N + 1)) for N in range(1, 21)]
assert all(s < norm2 for s in sums) and norm2 - sums[-1] < 0.025

ALT = ("Left: a bar chart over k from -8 to 8, with no bar at 0 and bars that shrink fast on both sides; the "
       "bars at 1 and -1 are the tallest. Right: twenty dots that rise toward a horizontal dashed line at height "
       "pi squared over 12, about 0.82, and stay below it.")

W = 0.32


@figure("a2-cip-bessel-bars", size=(FULL, 1.9), panels=2, aspect="auto", share=False, alt=ALT)
def bessel_bars(a, b):
    a.axes(-9.4, 8.8, 0, 2.9, xlabel="k", ylabel="", xticks=[-8, -4, 0, 4, 8], yticks=[2.5],
           yticklabels=["0.25"], zero="", over=0.6, origin=(-9.4, 0))
    for k in range(-8, 9):
        h = 10 * c2(k)       # 10 units of height for 1
        if h:
            a.polygon([(k - W, 0), (k + W, 0), (k + W, h), (k - W, h)], color="accent", width=style.CTRL,
                      fill=tint("accent", 0.5))
    a.caption = r"the bars $|c_k|^2$"
    b.axes(0, 21, 0, 9.5, xlabel="N", ylabel="", xticks=[5, 10, 15, 20], yticks=[5], yticklabels=["0.5"], zero="0",
           over=1.0)
    b.segment((0, 10 * norm2), (21, 10 * norm2), color="ink", width=style.CTRL, dash="dashed")
    b.label((21, 10 * norm2), r"\|f\|^2", pos="right", size="footnotesize")
    for N, s in enumerate(sums, start=1):
        b.point((N, 10 * s), color="accent", r=1.6)
    b.caption = r"the sums $\sum_{|k| \le N} |c_k|^2$"
