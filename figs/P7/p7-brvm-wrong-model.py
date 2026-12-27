"""P7, Chapter 11, fig:brvm-wrong-model. Twenty samples of 25 values from N(0, 4), from a generator with a fixed start. (a) The intervals
of the model with the variance 1. (b) The intervals with the true standard error. The program counts the intervals without 0.
"""

import math
import random

from mhb.figlib import FULL, figure

N, SAMPLES = 25, 20
rng = random.Random(11)
MEANS = [sum(rng.gauss(0, 2) for _ in range(N)) / N for _ in range(SAMPLES)]
SHORT, LONG = 1.96 / 5, 2 * 1.96 / 5
MISS = [sum(abs(m) > r for m in MEANS) for r in (SHORT, LONG)]
print("means", [round(m, 3) for m in MEANS], "without 0:", MISS)
assert abs(math.erf(1.96 / 2 / math.sqrt(2)) - 0.6729) < 5.1e-5
assert MISS == [7, 1]

ALT = ("Twenty horizontal intervals in each panel, one above the other, with a dot at the center and a vertical line at 0. (a) The intervals are short, and "
       "seven of them are dashed and miss the line. (b) The intervals have the same centers and twice the length, and one of them is dashed.")


@figure("p7-brvm-wrong-model", size=(FULL, 2.0), panels=2, share=False, aspect="auto", alt=ALT)
def wrong_model(a, b):
    for p, r, words in ((a, SHORT, "the intervals of the model"), (b, LONG, "with the true standard error")):
        p.axes(-2, 2, 0, SAMPLES + 1.2, xlabel="", ylabel="", xticks=[-2, -1, 0, 1, 2], yticks=(), over=0.25, zero="", origin=(0, 0))
        for i, m in enumerate(MEANS):
            y = i + 1
            dash = "dashed" if abs(m) > r else "solid"
            p.segment((m - r, y), (m + r, y), color="ink" if dash == "dashed" else "accent", width=1.0, dash=dash)
            p.point((m, y), r=1.2)
        p.caption = words
