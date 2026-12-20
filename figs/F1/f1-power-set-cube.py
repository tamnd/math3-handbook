"""F1, Chapter 4, fig:power-set-cube. The eight subsets of {1, 2, 3} as the corners of a cube.

The corner (x1, x2, x3) with each xi in {0, 1} stands for the subset of the i with xi = 1. An edge joins two subsets
that differ in one element. The path in the accent adds 1, then 2, then 3. The method: the program builds the
corners from the 2^3 lists of bits, checks that there are 8 different subsets, and checks that each edge changes
exactly one bit.
"""

import itertools

import numpy as np

from mhb.figlib import figure, style

CORNERS = list(itertools.product((0, 1), repeat=3))
SUBSETS = {b: frozenset(i + 1 for i in range(3) if b[i]) for b in CORNERS}
assert len(set(SUBSETS.values())) == 8
EDGES = [(p, q) for p, q in itertools.combinations(CORNERS, 2) if sum(abs(x - y) for x, y in zip(p, q)) == 1]
assert len(EDGES) == 12
PATH = [(0, 0, 0), (1, 0, 0), (1, 1, 0), (1, 1, 1)]


def name(b):
    s = SUBSETS[b]
    return r"\varnothing" if not s else r"\{" + ",".join(str(i) for i in sorted(s)) + r"\}"


# Label directions on the page, away from the cube.
POS = {(0, 0, 0): "below left", (1, 0, 0): "below", (0, 1, 0): "below", (0, 0, 1): "above left",
       (1, 1, 0): "below right", (1, 0, 1): "below left", (0, 1, 1): "above right", (1, 1, 1): "above right"}

ALT = ("A cube drawn in perspective. Its eight corners are labelled with the subsets of 1, 2, 3: the empty set at "
       "the front bottom corner, the whole set at the opposite corner. A path along three edges goes from the empty "
       "set through {1} and {1, 2} to {1, 2, 3}.")


@figure("f1-power-set-cube", size=(2.9, 2.4), view=(-35, 20), alt=ALT)
def cube(c):
    for p, q in EDGES:
        on_path = any((p, q) == (PATH[k], PATH[k + 1]) or (q, p) == (PATH[k], PATH[k + 1]) for k in range(3))
        if not on_path:
            c.segment3(np.array(p, float), np.array(q, float), color="muted", width=style.VECTOR)
    for k in range(3):
        c.segment3(np.array(PATH[k], float), np.array(PATH[k + 1], float), color="accent", width=style.CURVE)
    for b in CORNERS:
        c.point(np.array(b, float), name(b), pos=POS[b], color="accent" if b in PATH else "ink")
