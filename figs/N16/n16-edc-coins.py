"""N16, Chapter 10, fig:edc-coins. 200 sequences of a mixture of two coins, with the share of heads.

The rule, fixed before the run: one generator random.Random(1), 200 sequences of 400 throws, all of them drawn. The
first number of a sequence chooses the coin, 0.3 or 0.6 with the probability 1/2 each. The curves are drawn at n =
10, 20, ..., 400. The program asserts that after 400 throws each share is within 4.5 standard deviations of the
number of its coin, and that no share is within 0.02 of the mean 0.45.
"""

import math
import random

from mhb.figlib import FULL, figure, tint

G = random.Random(1)
RUNS = []
for _ in range(200):
    p = 0.3 if G.random() < 0.5 else 0.6
    heads, run = 0, []
    for n in range(1, 401):
        heads += G.random() < p
        if n % 10 == 0:
            run.append((n, heads / n))
    assert abs(run[-1][1] - p) < 4.5 * math.sqrt(p * (1 - p) / 400)
    assert abs(run[-1][1] - 0.45) > 0.02
    RUNS.append((p, run))
assert 60 < sum(p == 0.3 for p, _ in RUNS) < 140

ALT = ("Many thin curves over the number of throws from 10 to 400. At the left they fill one wide band. To the right"
       " they part into two groups, around 0.3 and around 0.6, with an empty space between them.")


@figure("n16-edc-coins", size=(FULL * 0.85, 2.6), aspect="auto", alt=ALT)
def coins(s):
    s.axes(0, 420, 0, 1.0, xlabel="n", ylabel="", xticks=[100, 200, 300, 400], xticklabels=["100", "200", "300", "400"],
           yticks=[0.3, 0.6, 1], yticklabels=["0.3", "0.6", "1"], zero="0", over=0.0)
    for p, run in RUNS:
        s.polyline(run, color=tint("accent", 0.35) if p == 0.6 else tint("ink", 0.45), width=0.25)
    for p in (0.3, 0.6):
        s.segment((0, p), (410, p), color="ink", width=0.7, dash="dashed")
