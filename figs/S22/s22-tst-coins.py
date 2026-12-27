"""S22, Chapter 10, fig:tst-coins (03-tst-proportion.md).

1000 simulated runs of 100 tosses of a fair coin (seed 7). The bars show how often each count of heads came up.
A count of 61 or more came up 18 times in 1000; the exact chance is 0.0176. A count at least 11 away from 50
(61 or more, or 39 or fewer) came up 36 times; the exact chance is 0.0352.
"""
from fractions import Fraction

from mhb.figlib import FULL, figure
from s22_infer_draw import bars, binom, successes

N, REPS = 100, 1000
S = successes(7, N, 0.5, REPS)
assert sum(1 for k in S if k >= 61) == 18 and sum(1 for k in S if k >= 61 or k <= 39) == 36
EXACT = sum(binom(N, Fraction(1, 2), k) for k in range(61, N + 1))
assert round(float(EXACT), 4) == 0.0176
FREQ = {k: S.count(k) / REPS for k in range(30, 71)}


@figure("s22-tst-coins", size=(FULL, 2.0), aspect="auto", alt="A bar chart of the number of heads in 1000 simulated runs of 100 tosses of a fair coin, on a scale from 30 to 70. The bars form a bell centred at 50, with a top a little above 0.08. The bars at 61 and above are in colour; they are short, and together they count 18 runs of 1000. A dashed line marks 61.")
def coins(c):
    c.axes(30, 71, 0, 0.1, xticks=[30, 40, 50, 60, 70], yticks=[0, 0.04, 0.08], xlabel=r"\text{heads}", ylabel=r"\text{share of runs}",
           origin=(30, 0), zero="", over=0.004)
    bars(c, [(k, f) for k, f in FREQ.items() if k < 61], 1, color="muted", k=0.75, lw=0.3)
    bars(c, [(k, f) for k, f in FREQ.items() if k >= 61], 1, color="accent", k=0.2, lw=0.3)
    c.segment((60.5, 0), (60.5, 0.07), color="ink", dash="dashed")
    c.text((60.8, 0.07), "61 or more: 18 runs", pos="right", size="footnotesize")
