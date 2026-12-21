"""D4, Chapter 3, fig:smm-delta. Two copies of K_4 that share a triangle, an edge or one vertex.

Each panel draws two 4-sets S and T of vertices of G(n, p) with the edges of their copies of K_4: the edges of S
solid, the edges of T dashed, and the common edges thick. The program counts the edges of the union, which are
6 + 6 - 3 = 9, 6 + 6 - 1 = 11 and 12, so that both copies are present with probability p^9, p^11 and p^12. It checks
these counts, and that only the pairs with a common edge are dependent: when S and T share at most one vertex, their
edge sets are disjoint.
"""

from itertools import combinations

from mhb.figlib import FULL, figure

PANELS = [
    ({"a": (0, 0.75), "b": (-0.7, -0.45), "c": (0.7, -0.45), "d": (-1.5, 0.75), "e": (1.5, 0.75)}, "abcd", "abce",
     r"share a triangle: $p^{9}$"),
    ({"a": (0, 0.6), "b": (0, -0.6), "c": (-1.2, 0.6), "d": (-1.2, -0.6), "e": (1.2, 0.6), "f": (1.2, -0.6)}, "abcd",
     "abef", r"share an edge: $p^{11}$"),
    ({"a": (0, 0), "b": (-0.7, 0.6), "c": (-1.4, 0), "d": (-0.7, -0.6), "e": (0.7, 0.6), "f": (1.4, 0),
      "g": (0.7, -0.6)}, "abcd", "aefg", r"share a vertex: $p^{12}$"),
]


def edges(s):
    return {frozenset(e) for e in combinations(s, 2)}


for pos, s, t, _ in PANELS:
    assert set(s) | set(t) == set(pos)
UNION = [len(edges(s) | edges(t)) for _, s, t, _ in PANELS]
COMMON = [len(edges(s) & edges(t)) for _, s, t, _ in PANELS]
assert UNION == [9, 11, 12] and COMMON == [3, 1, 0]

ALT = ("Three panels, each with two copies of K_4 drawn on points, one with solid edges and one with dashed edges. "
       "(a) The copies share three vertices and the three edges between them, drawn thick: 9 edges in all. (b) They "
       "share two vertices and one thick edge: 11 edges. (c) They share one vertex and no edge: 12 edges.")


@figure("d4-smm-delta", size=(FULL, 1.5), panels=3, share=True, alt=ALT)
def delta(*panels):
    for cv, (pos, s, t, cap) in zip(panels, PANELS):
        both = edges(s) & edges(t)
        for e in edges(s) - both:
            u, v = sorted(e)
            cv.segment(pos[u], pos[v], color="series1", width=0.8)
        for e in edges(t) - both:
            u, v = sorted(e)
            cv.segment(pos[u], pos[v], color="series2", dash="dashed", width=0.8)
        for e in both:
            u, v = sorted(e)
            cv.segment(pos[u], pos[v], color="ink", width=2.0)
        for p in pos.values():
            cv.point(p, r=2.0)
        cv.caption = cap
