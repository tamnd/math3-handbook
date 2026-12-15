"""D1, Chapter 3, fig:subset-chain. The subsets of {1, 2, 3} as the corners of a cube, by size.

The subsets sit in four levels by size, from the empty set at the bottom to {1, 2, 3} at the top, and an edge joins
two subsets that differ in one element. The face of the four subsets without 3 and the face of the four with 3 are
shaded, and the edges that add the element 3 are dashed. The method: the program lists the subsets, places level k
in a row, joins S and T when S is T minus one element, and checks that there are 12 edges, that the levels have
binom(3, k) subsets, that the dashed edges are a bijection from the subsets without 3 to those with 3, and that the
2-subsets split as binom(2, 2) + binom(2, 1), Pascal's rule for binom(3, 2).
"""

from itertools import combinations
from math import comb

from mhb.figlib import FULL, figure, tint

SUBSETS = [frozenset(s) for k in range(4) for s in combinations((1, 2, 3), k)]
LEVELS = [[s for s in SUBSETS if len(s) == k] for k in range(4)]
assert [len(L) for L in LEVELS] == [comb(3, k) for k in range(4)]

# places: the level is the height, and within a level the subsets without 3 come first
X = {frozenset(): 0.0, frozenset({1}): -1.0, frozenset({2}): 0.0, frozenset({3}): 1.0,
     frozenset({1, 2}): -1.0, frozenset({1, 3}): 0.0, frozenset({2, 3}): 1.0, frozenset({1, 2, 3}): 0.0}
H = 0.85
POS = {s: (1.25 * X[s], H * len(s)) for s in SUBSETS}

EDGES = [(s, t) for s in SUBSETS for t in SUBSETS if s < t and len(t) == len(s) + 1]
assert len(EDGES) == 12
ADD3 = [(s, t) for s, t in EDGES if t - s == {3}]
assert sorted(len(s) for s, _ in ADD3) == [0, 1, 1, 2] and len({s for s, _ in ADD3}) == 4
without3 = [s for s in LEVELS[2] if 3 not in s]
with3 = [s for s in LEVELS[2] if 3 in s]
assert len(without3) == comb(2, 2) and len(with3) == comb(2, 1)

ALT = ("Eight labelled points in four levels. At the bottom the empty set; above it the sets {1}, {2}, {3}; above "
       "them {1,2}, {1,3}, {2,3}; at the top {1,2,3}. Lines join sets that differ in one element, twelve lines in "
       "all. The four sets without 3, the empty set, {1}, {2} and {1,2}, form a shaded parallelogram on the left, "
       "and the four sets with 3 form a shaded parallelogram on the right. The four lines that add 3 are dashed. "
       "On the right the counts 1, 3, 3, 1 of the levels.")


def name(s):
    return r"\varnothing" if not s else r"\{" + ",".join(str(i) for i in sorted(s)) + r"\}"


@figure("d1-subset-chain", size=(FULL * 0.8, 2.6), alt=ALT)
def chain(c):
    left = [POS[frozenset(s)] for s in ((), (1,), (1, 2), (2,))]
    right = [POS[frozenset(s)] for s in ((3,), (1, 3), (1, 2, 3), (2, 3))]
    c.polygon(left, fill=tint("muted", 0.85), color=None)
    c.polygon(right, fill=tint("accent", 0.85), color=None)
    for s, t in EDGES:
        if (s, t) in ADD3:
            c.segment(POS[s], POS[t], color="accent", width=0.8, dash="dashed")
        else:
            c.segment(POS[s], POS[t], color="ink", width=0.8)
    for s in SUBSETS:
        col = "accent" if 3 in s else "ink"
        c.circle(POS[s], 0.24, color=col, width=0.6, fill="white")
        c.label(POS[s], name(s), pos="center", size="footnotesize", color=col)
    for k in range(4):
        c.label((1.75, H * k), r"\tbinom{3}{%d} = %d" % (k, comb(3, k)), pos="right", size="footnotesize")
