"""C13, Chapter 4, fig:imps-tilting. The log10 of P(S_100 = k) for k = 30, ..., 100, for a fair coin (dots) and for
the coin with the head probability 0.8 (circles), with a dashed line at k = 80. Checked against Section 4.6:
p_100 = P(S_100 >= 80) = 5.579545e-10 for the fair coin, and the tilted coin hits the event with the probability
0.5595."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import FULL, figure, style  # noqa: E402

import math  # noqa: E402

N = 100
KS = range(30, N + 1)


def lpmf(k, p):
    """The log10 of the binomial probability of k heads in N tosses."""
    lc = math.lgamma(N + 1) - math.lgamma(k + 1) - math.lgamma(N - k + 1)
    return (lc + k * math.log(p) + (N - k) * math.log(1 - p)) / math.log(10)


P100 = sum(10 ** lpmf(k, 0.5) for k in range(80, N + 1))
HIT = sum(10 ** lpmf(k, 0.8) for k in range(80, N + 1))
assert abs(P100 / 5.579545e-10 - 1) < 1e-6
assert abs(HIT - 0.5595) < 0.0005
assert min(lpmf(k, p) for k in KS for p in (0.5, 0.8)) > -32

ALT = ("A plot of two binomial laws of S_100 on a log scale from 10 to the minus 32 to 1, for k from 30 to 100. "
       "Dots show the fair coin, with its top at 50, and circles show the tilted coin, with its top at 80. A dashed "
       "line at k = 80 marks the edge of the event.")


@figure("c13-imps-tilting", size=(FULL, 3.0), aspect="auto", alt=ALT)
def draw(c):
    c.axes(30, 100, -32, 0, xlabel="k", ylabel=r"\mathbb{P}(S_{100} = k)", xticks=range(30, 101, 10),
           yticks=range(-32, 1, 8), yticklabels=[f"10^{{{j}}}" for j in range(-32, 1, 8)], origin=(30, -32),
           over=1.5)
    c.segment((80, -32), (80, 0), color="muted", width=style.CTRL, dash="dashed")
    c.scatter([(k, lpmf(k, 0.5)) for k in KS], color="series1", r=1.4)
    for k in KS:
        c.point((k, lpmf(k, 0.8)), color="series2", hollow=True, r=1.4)
    c.label((40, lpmf(40, 0.5)), r"p = 0.5", pos="above left", color="series1", size="footnotesize")
    c.label((88, lpmf(88, 0.8)), r"p = 0.8", pos="above right", color="series2", size="footnotesize")
