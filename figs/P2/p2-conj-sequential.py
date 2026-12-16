"""P2, Chapter 7, fig:conj-sequential (02-conj-beta-binomial.md). The posterior after 0, 1, 5, 20 and 100 tosses.

The coin has the true p = 0.6; numpy's default_rng(286) gives the tosses. The program asserts the head counts 1, 3,
12 and 60 after 1, 5, 20 and 100 tosses, so that the posteriors from the uniform prior are Beta(2, 1), Beta(4, 3),
Beta(13, 9) and Beta(61, 41), and the last standard deviation 0.048.
"""

import math

import numpy as np
from conjkit import beta_pdf, graph

from mhb.figlib import FULL, figure, style

TOSS = (np.random.default_rng(286).random(100) < 0.6).astype(int)
STEPS = [0, 1, 5, 20, 100]
HEADS = [int(TOSS[:n].sum()) for n in STEPS]
assert HEADS == [0, 1, 3, 12, 60]
A, B = 61, 41
assert round(math.sqrt(A * B / ((A + B) ** 2 * (A + B + 1))), 3) == 0.048

ALT = ("Five density curves over p from 0 to 1. A flat line at height 1 for no tosses. A rising straight line for one "
       "toss. Wider and lower humps after 5 and 20 tosses, and a tall narrow peak near 0.6 after 100 tosses.")

DASH = ["solid", "dashed", "dotted", "dash dot", "solid"]
PEAK = {1: (1.0, 2.0, "right"), 5: (0.44, 2.15, "left"), 20: (0.48, 3.4, "left"), 100: (0.66, 7.9, "right")}


@figure("p2-conj-sequential", size=(FULL, 2.3), aspect="auto", alt=ALT)
def sequential(a):
    a.axes(0, 1, 0, 8.6, xlabel="p", ylabel="density", xticks=[0, 0.2, 0.4, 0.6, 0.8, 1], yticks=[2, 4, 6, 8],
           origin=(0, 0), zero="", over=0.05)
    a.segment((0.6, 0), (0.6, 8.6), color="muted", width=style.CONSTR, dash="dashed")
    for i, (n, k) in enumerate(zip(STEPS, HEADS)):
        col = "accent" if n == 100 else ("muted" if n == 0 else "ink")
        a.curve(graph(lambda p: beta_pdf(p, 1 + k, 1 + n - k), 0.001, 0.999), color=col,
                width=style.CURVE if n == 100 else style.VECTOR, dash=DASH[i])
        if n in PEAK:
            x, y, pos = PEAK[n]
            a.label((x, y), rf"n = {n}", pos=pos, color=col)
    a.label((0.1, 1.0), r"n = 0", pos="above", color="muted")
