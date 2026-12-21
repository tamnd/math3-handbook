"""D4, Chapter 4, fig:gnp-density. A graph H, its densest subgraph and the maximum density m(H).

H is K_4 on the vertices 0, 1, 2, 3 with the path 3, 4, 5 attached, so it has 6 vertices and 8 edges. The method: the
program lists the 63 nonempty sets S of vertices and the number of edges of H inside S. Panel (b) plots the distinct
pairs (|S|, e(S)) and the lines e = m v for m = d(H) = 4/3 and m = m(H). The program checks that the largest ratio
e(S)/|S| is 3/2, that only S = {0, 1, 2, 3} attains it, and that d(H) = 4/3 is smaller.
"""

from fractions import Fraction
from itertools import combinations

from mhb.figlib import FULL, figure, style

V = range(6)
E = [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3), (3, 4), (4, 5)]
SETS = [s for k in range(1, 7) for s in combinations(V, k)]
assert len(SETS) == 63


def inside(s):
    return sum(1 for u, v in E if u in s and v in s)


RATIO = {s: Fraction(inside(s), len(s)) for s in SETS}
M = max(RATIO.values())
BEST = [s for s in SETS if RATIO[s] == M]
D = Fraction(len(E), 6)
assert M == Fraction(3, 2) and BEST == [(0, 1, 2, 3)] and D == Fraction(4, 3) < M
PTS = sorted({(len(s), inside(s)) for s in SETS})
POS = {0: (0, 0), 1: (1, 0), 2: (0, 1), 3: (1, 1), 4: (2, 1.35), 5: (3, 1.35)}

ALT = ("(a) A graph with six vertices: four of them form a complete graph K_4, drawn thick, and a path of two more "
       "edges hangs from one of its corners. (b) A plot of the number of edges against the number of vertices for "
       "every nonempty set of vertices, with two lines from the origin: a dotted line of slope 4/3 through the point "
       "(6, 8) of the whole graph, and a steeper dashed line of slope 3/2 through the point (4, 6) of the K_4. No "
       "point lies above the dashed line.")


@figure("d4-gnp-density", size=(FULL, 2.2), panels=2, share=False, aspect="auto", ratios=(1, 1.2), alt=ALT)
def density(a, b):
    for u, v in E:
        k4 = u < 4 and v < 4
        a.segment(POS[u], POS[v], color="accent" if k4 else "ink", width=style.CURVE if k4 else style.VECTOR)
    for v in V:
        a.point(POS[v], r=2.4, color="accent" if v < 4 else "ink")
    a.caption = r"$H$ and its $K_4$"
    b.axes(0, 6.5, 0, 9, xlabel="v", ylabel="e", xticks=[1, 2, 3, 4, 5, 6], yticks=[2, 4, 6, 8])
    b.segment((0, 0), (6, 9), color="accent", dash="dashed", width=style.CTRL)
    b.segment((0, 0), (6.5, 6.5 * 4 / 3), color="ink", dash="dotted", width=style.CTRL)
    for x, y in PTS:
        b.point((x, y), r=1.7, color="accent" if (x, y) == (4, 6) else "ink")
    b.label((4, 6), "K_4", pos="above left", size="footnotesize", color="accent")
    b.label((6, 8), "H", pos="below right", size="footnotesize")
    b.caption = r"$m(H) = 3/2 > d(H) = 4/3$"
