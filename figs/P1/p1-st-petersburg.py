"""P1, Chapter 4, fig:exp-st-petersburg. The St Petersburg game: payoffs 2^n with probabilities 2^(-n).

Panel (a): for n = 1 to 6, the probability 2^(-n) of the payoff 2^n (bars), and the contribution 2^n 2^(-n) = 1 of
that payoff to the mean (dots); the partial sums of the mean are 1, 2, 3, ... Panel (b): the mean payoff of the
first n games in one run of 2^16 games with a fixed seed, against log2 n, with the line log2 n of Feller's law.
The program checks the contributions, that the mean of the run grows from below 12 at n = 2^10 to above 18 at
n = 2^16, and that it stays below 30.
"""

import numpy as np

from mhb.figlib import FULL, figure, style, tint

NS = range(1, 7)
assert all(2 ** n * 2.0 ** (-n) == 1 for n in NS)
G = 2 ** 16
rng = np.random.default_rng(33)
Y = 2.0 ** rng.geometric(0.5, G)
M = np.cumsum(Y) / np.arange(1, G + 1)
assert M[2 ** 10 - 1] < 12 and M[-1] > 18 and M[15:].max() < 30
IDX = np.unique(np.round(np.logspace(np.log10(16), np.log10(G), 1500)).astype(int) - 1)

ALT = ("Two panels. (a) Six bars that halve in height, from 1/2 at the payoff 2 to 1/64 at the payoff 64, with a "
       "dot at the height 1 above each. (b) The mean payoff of n games against the base 2 logarithm of n, from 4 to "
       "16. It wanders between about 7 and 25 with sudden jumps, and it grows with n, near the grey line log2 n.")


@figure("p1-st-petersburg", size=(FULL, 2.3), panels=2, share=False, aspect="auto", alt=ALT)
def stpetersburg(a, b):
    for n in NS:
        h = 2.0 ** (-n)
        a.polygon([(n - 0.3, 0), (n + 0.3, 0), (n + 0.3, h), (n - 0.3, h)], fill=tint("accent", 0.75),
                  color="accent", width=0.6)
        a.point((n, 1), color="ink", r=1.8)
    a.axes(0.4, 6.6, 0, 1.2, xlabel=r"\text{payoff}", ylabel="", xticks=list(NS), yticks=[0.5, 1],
           xticklabels=[str(2 ** n) for n in NS], origin=(0.4, 0), zero="")
    a.label((3.5, 1), r"2^n \cdot 2^{-n} = 1", pos="above", size="footnotesize", gap=4)
    a.label((1.3, 0.5), r"\mathbb{P} = 2^{-n}", pos="right", size="footnotesize")
    a.caption = "probabilities and contributions"
    x = np.log2(IDX + 1)
    b.axes(4, 16, 0, 28, xlabel=r"\log_2 n", ylabel="", xticks=[4, 8, 12, 16], yticks=[10, 20], origin=(4, 0),
           zero="")
    b.segment((4, 4), (16, 16), color="muted", width=style.VECTOR)
    b.curve(list(zip(x, M[IDX])), color="accent", width=style.VECTOR)
    b.caption = "the mean payoff of $n$ games"
