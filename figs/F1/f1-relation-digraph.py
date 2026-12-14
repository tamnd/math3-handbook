"""F1, Chapter 6, fig:relation-digraph. The relation "a divides b" on {1, ..., 6} as a directed graph.

The element 1 sits in the middle and 2, 4, 6, 3, 5 on a regular pentagon round it, so that the arrows 2 to 4,
2 to 6 and 3 to 6 are sides of the pentagon. There is an arrow from a to b when a
divides b and a differs from b, and a small loop at a for the pair (a, a). The method: the program forms the pairs
from the rule b % a == 0, checks that there are 14 of them, and draws one loop or arrow for each.
"""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _f1 import dots, link, loop_arrow  # noqa: E402

from mhb.figlib import figure  # noqa: E402

A = [1, 2, 3, 4, 5, 6]
PAIRS = [(a, b) for a in A for b in A if b % a == 0]
assert len(PAIRS) == 14

R = 1.15
ANG = {2: 90, 4: 18, 6: 162, 3: 234, 5: 306}
POS = {1: (0.0, 0.0)}
POS.update({k: (R * math.cos(math.radians(t)), R * math.sin(math.radians(t))) for k, t in ANG.items()})
SIDE = {1: 126, **{k: t + 100 for k, t in ANG.items()}}
TOWARD = {**ANG, 1: 270}

ALT = ("Six dots: 1 in the middle and 2, 4, 6, 3, 5 round it. Arrows go from 1 to each other dot, from 2 to 4, from "
       "2 to 6 and from 3 to 6. Each dot has a small loop.")


@figure("f1-relation-digraph", size=(2.7, 2.6), alt=ALT)
def digraph(c):
    for a, b in PAIRS:
        if a == b:
            loop_arrow(c, POS[a], toward=TOWARD[a], color="accent", r=0.15)
        else:
            link(c, POS[a], POS[b], shrink=0.11)
    for a in A:
        dots(c, [POS[a]], [None])
        t = math.radians(SIDE[a])
        c.label((POS[a][0] + 0.26 * math.cos(t), POS[a][1] + 0.26 * math.sin(t)), str(a), pos="center")
