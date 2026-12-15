"""P1, Chapter 4, fig:exp-markov-bound. Markov's inequality for the exponential law with the mean 1.

Panel (a): the density e^(-x), with the tail P(X >= 2) = e^(-2) shaded. Panel (b): the tail e^(-a) against the
Markov bound E[X]/a = 1/a, for a in (0, 5]; the dashed line is the trivial bound 1. The program checks that the
bound lies above the tail on a grid and that it is at least 1 for a <= 1.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure, style

A = np.linspace(0.01, 5, 500)
assert np.all(1 / A >= np.exp(-A))
assert np.all(1 / A[A <= 1] >= 1)
assert abs(math.exp(-2) - 0.1353) < 1e-4

ALT = ("Two panels. (a) The exponential density falling from 1, with the area to the right of 2 shaded. (b) Two "
       "curves against a: the tail e to the minus a, falling from 1, and the bound 1 over a, which comes down from "
       "above and stays above the tail; a dashed line marks the height 1.")


@figure("p1-markov-bound", size=(FULL, 2.2), panels=2, share=False, aspect="auto", alt=ALT)
def markov(a, b):
    xs = np.linspace(2, 5, 60)
    a.region([(2, 0)] + [(x, math.exp(-x)) for x in xs] + [(5, 0)], k=0.65)
    a.axes(0, 5.2, 0, 1.1, xlabel="x", ylabel="", xticks=[1, 2, 3, 4, 5], yticks=[1])
    a.function(lambda x: math.exp(-x), 0, 5.2, color="accent", width=style.CURVE)
    a.label((2.6, 0.03), r"\mathbb{P}(X \ge 2)", pos="above right", size="scriptsize", gap=10)
    a.caption = "the density and a tail"
    b.axes(0, 5.2, 0, 1.6, xlabel="a", ylabel="", xticks=[1, 2, 3, 4, 5], yticks=[1])
    b.helper((0, 1), (5.2, 1))
    b.function(lambda x: 1 / x, 0.64, 5.2, color="muted", width=style.VECTOR)
    b.function(lambda x: math.exp(-x), 0, 5.2, color="accent", width=style.CURVE)
    b.label((3, 1 / 3), r"\tfrac1a", pos="above right", size="footnotesize", color="muted")
    b.label((1.6, math.exp(-1.6)), "e^{-a}", pos="below left", size="footnotesize")
    b.caption = "the tail and the bound"
