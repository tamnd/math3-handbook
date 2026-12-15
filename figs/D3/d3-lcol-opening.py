"""D3, Chapter 7, fig:lcol-opening. K_{3,3} with lists of size 2 that admit no coloring.

The top row a1, a2, a3 and the bottom row b1, b2, b3 are the two sides, and both rows carry the lists {1,2}, {1,3},
{2,3}. The method: the program searches all choices of colors from the lists and checks that none is proper, and it
checks that the graph has a proper coloring with two colors.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from d3kit import edge  # noqa: E402
from lcolkit import dot, list_coloring, lst  # noqa: E402

from mhb.figlib import figure  # noqa: E402

LISTS = [(1, 2), (1, 3), (2, 3)]
TOP, BOT = ["a1", "a2", "a3"], ["b1", "b2", "b3"]
POS = {v: (1.1 * i, 1.0) for i, v in enumerate(TOP)} | {v: (1.1 * i, 0.0) for i, v in enumerate(BOT)}
EDGES = [(a, b) for a in TOP for b in BOT]
L = {v: LISTS[i] for i, v in enumerate(TOP)} | {v: LISTS[i] for i, v in enumerate(BOT)}
assert list_coloring(EDGES, L) is None
assert list_coloring(EDGES, {v: (1, 2) for v in POS}) is not None

ALT = ("The complete bipartite graph with three dots on top and three below, each top dot joined to each bottom dot. "
       "In each row the dots carry the lists {1,2}, {1,3} and {2,3}, from left to right.")


@figure("d3-lcol-opening", size=(2.3, 1.45), alt=ALT)
def opening(c):
    for a, b in EDGES:
        edge(c, POS[a], POS[b])
    for v, p in POS.items():
        dot(c, p, label=lst(L[v]), pos="above" if v in TOP else "below")
