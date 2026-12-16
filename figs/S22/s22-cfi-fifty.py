"""S22, Chapter 9, fig:cfi-fifty (03-cfi-meaning.md).

Fifty simulated samples of n = 100 from a population with p = 0.4 (seed 5), each with its 95% interval
p-hat +- 1.96 sqrt(p-hat (1 - p-hat) / n). Forty-eight intervals cover p = 0.4; two miss it, one on each side
(p-hat = 0.25 and p-hat = 0.51). The exact chance that such an interval covers 0.4 is 0.948.
"""
import math

from mhb.figlib import FULL, figure
from s22_infer_draw import binom, successes

P, N, REPS = 0.4, 100, 50
PHAT = [k / N for k in successes(5, N, P, REPS)]


def margin(ph):
    return 1.96 * math.sqrt(ph * (1 - ph) / N)


MISS = [i for i, ph in enumerate(PHAT) if abs(ph - P) > margin(ph)]
assert MISS == [1, 5] and [PHAT[i] for i in MISS] == [0.25, 0.51]
EXACT = sum(binom(N, P, k) for k in range(N + 1) if abs(k / N - P) <= margin(k / N))
assert round(EXACT, 3) == 0.948


@figure("s22-cfi-fifty", size=(FULL, 3.4), aspect="auto", alt="Fifty horizontal intervals stacked from top to bottom on a scale from 0.15 to 0.65, with a dashed vertical line at p = 0.4. Forty-eight intervals in colour cross the line. Two intervals in black miss it: the second from the top lies to the left of the line, around 0.25, and the sixth lies to the right, around 0.51.")
def fifty(c):
    c.axes(0.15, 0.65, 0, 51, xticks=[0.2, 0.3, 0.4, 0.5, 0.6], yticks=(), xlabel=r"p", ylabel="",
           origin=(0.15, 0), zero="", over=0.015)
    c.segment((P, 0), (P, 51), color="muted", dash="dashed")
    for i, ph in enumerate(PHAT):
        y = 50 - i
        m = margin(ph)
        col = "ink" if i in MISS else "accent"
        c.segment((ph - m, y), (ph + m, y), color=col, width=1.6 if i in MISS else 0.9)
        c.point((ph, y), color=col, r=1.1)
