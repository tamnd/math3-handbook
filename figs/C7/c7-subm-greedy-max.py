"""C7, Chapter 9, fig:subm-greedy-max. The missing part of the optimum after each step of the greedy choice.

The town has ten by ten blocks and ten places, and each place covers a square of five by five blocks. The program runs the
greedy choice, finds the best six places by a complete search, and checks the bound (5/6)^i of the proof."""

from itertools import combinations
from math import e

from mhb.figlib import figure

UP = 3.0  # the scale of the vertical axis
PLACES = [(0, 4), (1, 4), (4, 0), (4, 4), (4, 7), (5, 0), (6, 2), (7, 9), (8, 5), (9, 3)]
REACH = [{(x, y) for x in range(10) for y in range(10) if max(abs(x - a), abs(y - b)) <= 2} for a, b in PLACES]
K = 6
best = max(len(set().union(*(REACH[p] for p in T))) for T in combinations(range(10), K))
seen, values = set(), [0]
for _ in range(K):
    p = max(range(10), key=lambda q: (len(seen | REACH[q]), -q))
    seen |= REACH[p]
    values.append(len(seen))
assert best == 87 and values == [0, 25, 41, 56, 67, 77, 83]
MISSING = [(best - v) / best for v in values]
BOUND = [(1 - 1 / K) ** i for i in range(K + 1)]
assert all(m <= b + 1e-12 for m, b in zip(MISSING, BOUND)) and BOUND[K] < 1 / e

ALT = ("A diagram with the number of steps from 0 to 6 on the horizontal axis and the missing part of the optimum from 0 to 1 on the vertical "
       "axis. The solid line with points falls from 1 to 0.71, 0.53, 0.36, 0.23, 0.11 and 0.05. The dashed line of the bound falls from 1 to "
       "0.83, 0.69, 0.58, 0.48, 0.40 and 0.33. A dotted horizontal line at 1/e, about 0.37, lies above the end of the dashed line.")


@figure("c7-subm-greedy-max", size=(3.9, 2.3), alt=ALT)
def greedy_max(c):
    c.view(-1.0, 7.8, -0.6, 4.2)
    c.axes(0, 6.6, 0, 3.4, xlabel="i", ylabel=r"\text{missing}", xticks=[1, 2, 3, 4, 5, 6], yticks=[UP / 2, UP],
           yticklabels=["0.5", "1"])
    c.segment((0, UP / e), (6.4, UP / e), color="muted", width=0.9, dash="dotted")
    c.label((6.4, UP / e), "1/e", pos="right", size="scriptsize")
    c.path([(i, UP * b) for i, b in enumerate(BOUND)], color="ink", width=1.2, dash="dashed")
    c.path([(i, UP * m) for i, m in enumerate(MISSING)], color="accent", width=1.7)
    for i, m in enumerate(MISSING):
        c.point((i, UP * m), color="accent")
    c.label((3, UP * BOUND[3]), r"(5/6)^i", pos="above right", size="footnotesize")
    c.label((1.5, 1.7), r"\text{greedy}", pos="below left", color="accent", size="footnotesize")
