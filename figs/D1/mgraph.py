"""The bipartite graph of D1, Chapter 12, shared by fig:matching, fig:hall-violator, fig:konig-cover and
fig:augmenting-path.

The left side X has the vertices x1 to x5, the right side Y the vertices y1 to y5. The neighbourhoods are
N(x1) = {y1, y2}, N(x2) = {y1, y3}, N(x3) = {y2, y4, y5}, N(x4) = {y1} and N(x5) = {y1, y3}. The set
S = {x2, x4, x5} has only the two neighbours y1 and y3, so no matching covers X, and the largest matchings have 4 edges.
"""

from itertools import combinations

X = ["x1", "x2", "x3", "x4", "x5"]
Y = ["y1", "y2", "y3", "y4", "y5"]
ADJ = {"x1": ["y1", "y2"], "x2": ["y1", "y3"], "x3": ["y2", "y4", "y5"], "x4": ["y1"], "x5": ["y1", "y3"]}
EDGES = [(x, y) for x in X for y in ADJ[x]]
POS = {**{x: (0.0, -0.55 * i) for i, x in enumerate(X)}, **{y: (1.6, -0.55 * i) for i, y in enumerate(Y)}}
LAB = {v: v[0] + "_" + v[1] for v in POS}
LPOS = {**{x: "left" for x in X}, **{y: "right" for y in Y}}
MATCHING = [("x1", "y2"), ("x2", "y3"), ("x3", "y4"), ("x4", "y1")]
S = ["x2", "x4", "x5"]
COVER = ["x1", "x3", "y1", "y3"]


def is_matching(m):
    ends = [v for e in m for v in e]
    return all(e in EDGES for e in m) and len(ends) == len(set(ends))


def largest():
    return max(k for k in range(len(EDGES) + 1) if any(is_matching(c) for c in combinations(EDGES, k)))


def covers(c):
    return all(x in c or y in c for x, y in EDGES)


assert is_matching(MATCHING) and len(MATCHING) == largest() == 4
assert covers(COVER) and len(COVER) == 4
assert len({y for x in S for y in ADJ[x]}) == 2
