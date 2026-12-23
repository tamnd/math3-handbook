"""P8, Chapter 1, fig:sgv-opening. The number H of heads in 1,000 tosses of a fair coin.

Panel (a): the law of H, with the threshold 600. Panel (b): the exact tail P(H >= 500 + t) for t = 0, 5, ..., 120
from sums of integers, Hoeffding's bound exp(-t^2/500) and Chebyshev's bound 250/t^2, on a logarithmic scale. The
program checks the three values at t = 100 and that the tail is below both bounds.
"""

import math

from mhb.figlib import FULL, figure

N = 1000
LAW = [math.comb(N, k) / 2 ** N for k in range(N + 1)]


def tail(k):
    return sum(math.comb(N, j) for j in range(k, N + 1)) / 2 ** N


def hoeffding(t):
    return math.exp(-t * t / 500)


def chebyshev(t):
    return 250 / (t * t)


TAIL = {t: tail(500 + t) for t in range(0, 121, 5)}
assert math.isclose(TAIL[100], 1.3642e-10, rel_tol=1e-4)
assert math.isclose(hoeffding(100), 2.061e-9, rel_tol=1e-3) and math.isclose(chebyshev(100), 0.025)
assert all(p <= min(hoeffding(t), chebyshev(t) if t else 1) for t, p in TAIL.items() if t)
LO = -15
S0 = math.sqrt(250)     # Chebyshev's bound is 1 there

ALT = ("Two panels. (a) A narrow bell around 500 heads, with a mark at 600 far to the right of the bell. (b) Three "
       "falling graphs on a logarithmic scale: dots for the exact tail, a solid curve for Hoeffding's bound close "
       "above them, and a dashed curve for Chebyshev's bound that stays near the top.")


@figure("p8-sgv-opening", size=(FULL, 2.2), panels=2, share=False, aspect="auto", alt=ALT)
def opening(a, b):
    a.axes(430, 620, 0, 0.027, xlabel="k", ylabel="", xticks=[450, 500, 550, 600], yticks=[0.01, 0.02],
           yticklabels=["0.01", "0.02"], origin=(430, 0), over=0.0, zero="")
    a.curve([(k, LAW[k]) for k in range(430, 621)], color="series1")
    a.segment((600, 0), (600, 0.011), color="series2", width=0.8, dash="dashed")
    a.label((600, 0.011), r"k = 600", pos="above", size="footnotesize", color="series2")
    a.caption = r"the law: $\mathbb{P}(H = k)$"
    b.axes(0, 127, LO, 1.2, xlabel="t", ylabel="", xticks=[20, 40, 60, 80, 100, 120], yticks=[-15, -10, -5, 0],
           yticklabels=["10^{-15}", "10^{-10}", "10^{-5}", "1"], origin=(0, LO), over=0.0, zero="")
    b.curve([(t, math.log10(hoeffding(t))) for t in range(0, 121, 2)], color="series2", width=0.9)
    b.curve([(S0 + (120 - S0) * i / 80, math.log10(chebyshev(S0 + (120 - S0) * i / 80))) for i in range(81)],
            color="series3", width=0.9, dash="dashed")
    for t, p in TAIL.items():
        b.point((t, math.log10(p)), color="series1", r=1.4)
    b.label((90, math.log10(hoeffding(90))), r"e^{-t^2/500}", pos="above right", size="footnotesize", color="series2")
    b.label((90, math.log10(chebyshev(90))), r"250/t^2", pos="above", size="footnotesize", color="series3", gap=3)
    b.caption = r"the tail: $\mathbb{P}(H \ge 500 + t)$"
