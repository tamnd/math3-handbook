"""D7, Chapter 10, fig:flga-flags. The type with two adjacent vertices and its four flags of size 3.

The method: the third vertex 2 is adjacent to a subset of the roots 0 and 1. The four flags are pairwise not isomorphic.
"""

from itertools import combinations

from mhb.figlib import FULL, figure

from flagkit import graph, isomorphic

POS = {0: (0.0, 0.0), 1: (1.3, 0.0), 2: (0.65, 1.05)}
FLAGS = [[(0, 1)], [(0, 1), (0, 2)], [(0, 1), (1, 2)], [(0, 1), (0, 2), (1, 2)]]
assert not any(isomorphic(3, e, f, 2) for e, f in combinations(FLAGS, 2))
assert isomorphic(3, FLAGS[1], FLAGS[2])
ALT = ("Left: two squares with the numbers 1 and 2, joined by an edge. Right of a vertical line: four pictures of the same two "
       "squares with a third vertex above them. The third vertex is joined to no square, to square 1, to square 2, and to both.")


@figure("d7-flga-flags", size=(FULL, 1.05), aspect="equal", alt=ALT)
def flags(c):
    names = {0: "1", 1: "2"}
    graph(c, (0, 0), {0: POS[0], 1: POS[1]}, [(0, 1)], roots=(0, 1), names=names)
    c.label((0.65, 0.7), r"\sigma", pos="center")
    c.segment((2.1, -0.25), (2.1, 1.25), color="muted", width=0.6)
    for i, f in enumerate(FLAGS):
        graph(c, (2.9 + 2.3 * i, 0), POS, f, roots=(0, 1), names=names)
