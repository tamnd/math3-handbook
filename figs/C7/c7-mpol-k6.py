"""C7, Chapter 6, fig:mpol-k6. The two kinds of facets of the perfect matching polytope of K_6.

The program counts the perfect matchings: 15 in all, 12 without a given edge, 9 with one edge in a cut 3 + 3."""

from itertools import combinations

from mhb.figlib import FULL, figure

EDGES = list(combinations(range(1, 7), 2))
ALL = [m for m in combinations(EDGES, 3) if len({v for e in m for v in e}) == 6]
U = {1, 2, 3}


def across(m):
    return sum((p in U) != (q in U) for p, q in m)


assert len(ALL) == 15 and sum((1, 2) not in m for m in ALL) == 12
assert sum(across(m) == 1 for m in ALL) == 9 and sum(across(m) == 3 for m in ALL) == 6
SHOW = [((1, 3), (2, 5), (4, 6)), ((1, 2), (3, 4), (5, 6)), ((1, 4), (2, 5), (3, 6))]
assert all(m in ALL for m in SHOW) and (1, 2) not in SHOW[0] and [across(m) for m in SHOW[1:]] == [1, 3]

AT = {1: (0, 1.1), 2: (-0.7, 0), 3: (0, -1.1), 4: (1.9, 1.1), 5: (2.6, 0), 6: (1.9, -1.1)}
POS = {1: "above", 2: "left", 3: "below", 4: "above", 5: "right", 6: "below"}
ALT = ("Three pictures of the complete graph on 1 to 6 with thin gray edges, the vertices 1, 2, 3 on the left side and 4, 5, 6 on the right side. "
       "Left: the thick matching 13, 25, 46, and the edge 12 is dotted. Middle: the thick matching 12, 34, 56 and a vertical dashed line "
       "between the two sides; only 34 crosses it. Right: the thick matching 14, 25, 36, and all three edges cross the dashed line.")


@figure("c7-mpol-k6", size=(FULL, 1.75), panels=3, alt=ALT)
def k6(*panels):
    for i, (c, m) in enumerate(zip(panels, SHOW)):
        c.view(-1.15, 3.05, -1.6, 1.6)
        for e in EDGES:
            if i == 0 and e == (1, 2):
                c.segment(AT[1], AT[2], color="accent", width=1.4, dash="dotted")
            elif e not in m:
                c.segment(AT[e[0]], AT[e[1]], color="muted", width=0.3)
        for e in m:
            c.segment(AT[e[0]], AT[e[1]], color="accent", width=2.4)
        if i:
            c.segment((0.95, -1.5), (0.95, 1.5), color="ink", width=1.0, dash="dashed")
        for v, p in AT.items():
            c.point(p, str(v), pos=POS[v], r=2.0, size="footnotesize")
        c.caption = ("without the edge 12", "one edge across", "three edges across")[i]
