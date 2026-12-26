"""C7, Chapter 3, fig:spst-tree-dual. The components of Kruskal's algorithm on the map as a tree of sets.

The program runs alg:kruskal with the roads of 4 km in the order BE, BH, DG, DE, EH. It records the component that each
new road makes, and the dual value: the cost of the road minus the cost of the road that makes the next larger
component. It checks the inequality for each road and the value 31."""

import math

from mhb.figlib import FULL, figure

TOWN = {"A": (0, 0), "B": (2, 3), "C": (5, 1), "D": (6, 5), "E": (3, 6), "F": (9, 2), "G": (8, 7), "H": (0, 5)}
ROAD = {"BE": 4, "BH": 4, "DE": 4, "DG": 4, "EH": 4, "AB": 5, "AH": 5, "BC": 5, "CD": 5, "CF": 5, "AC": 6, "FG": 6}
ORDER = ["BE", "BH", "DG", "DE", "EH", "AB", "AH", "BC", "CD", "CF", "AC", "FG"]
assert sorted(ORDER) == sorted(ROAD) and all(ROAD[a] <= ROAD[b] for a, b in zip(ORDER, ORDER[1:]))
comp = {v: v for v in TOWN}
TREE, SETS = [], []
for r in ORDER:
    a, b = comp[r[0]], comp[r[1]]
    if a != b:
        u = "".join(sorted(a + b))
        for v in u:
            comp[v] = u
        TREE.append(r)
        SETS.append(u)
assert TREE == ["BE", "BH", "DG", "DE", "AB", "BC", "CF"]
UP = {s: next((t for t in SETS[i + 1:] if set(s) < set(t)), None) for i, s in enumerate(SETS)}
COST = {s: ROAD[r] for s, r in zip(SETS, TREE)}
Z = {s: COST[s] - (COST[UP[s]] if UP[s] else 0) for s in SETS}
assert Z == {"BE": 0, "BEH": 0, "DG": 0, "BDEGH": -1, "ABDEGH": 0, "ABCDEGH": 0, "ABCDEFGH": 5}
assert all(sum(z for s, z in Z.items() if set(r) <= set(s)) <= km for r, km in ROAD.items())
assert sum(z * (len(s) - 1) for s, z in Z.items()) == sum(ROAD[r] for r in TREE) == 31

ALT = ("Left: the map with the seven roads BE, BH, DG, DE, AB, BC and CF thick, and a closed curve around the towns B, D, "
       "E, G and H. Right: a tree of sets. At the bottom BE is below BEH, and DG is next to it. BEH and DG are below "
       "BDEGH. Above it, one after the other, are ABDEGH, ABCDEGH and all eight towns. The numbers next to the sets are 0 "
       "for BE, BEH, DG, ABDEGH and ABCDEGH, minus 1 for BDEGH, and 5 for all eight towns.")
POS = {"A": "below", "B": "below left", "C": "below", "D": "below right", "E": "above", "F": "right", "G": "above", "H": "left"}
AT = {"BE": (2.0, 0), "BEH": (2.0, 1.25), "DG": (6.0, 1.25), "BDEGH": (4.0, 2.5), "ABDEGH": (4.0, 3.75), "ABCDEGH": (4.0, 5.0),
      "ABCDEFGH": (4.0, 6.25)}


def hull(points):
    points = sorted(points)

    def half(ps):
        out = []
        for p in ps:
            while len(out) > 1 and ((out[-1][0] - out[-2][0]) * (p[1] - out[-2][1])
                                    <= (out[-1][1] - out[-2][1]) * (p[0] - out[-2][0])):
                out.pop()
            out.append(p)
        return out[:-1]
    return half(points) + half(points[::-1])


@figure("c7-spst-tree-dual", size=(FULL, 2.7), panels=2, share=False, alt=ALT)
def tree_dual(a, b):
    for r in ROAD:
        a.segment(TOWN[r[0]], TOWN[r[1]], color="ink", width=1.7 if r in TREE else 0.5)
    for r in ROAD:
        p, q = TOWN[r[0]], TOWN[r[1]]
        m = ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)
        a.circle(m, 0.32, color="white", fill="white", width=0.3)
        a.label(m, str(ROAD[r]), pos="center", size="scriptsize")
    circle = hull([(TOWN[v][0] + 0.75 * math.cos(math.pi * k / 24), TOWN[v][1] + 0.75 * math.sin(math.pi * k / 24))
                   for v in "BDEGH" for k in range(48)])
    a.polygon(circle, color="accent", width=1.1)
    for v, p in TOWN.items():
        a.point(p, v, pos=POS[v], r=1.9, size="footnotesize")
    for s, t in UP.items():
        if t:
            b.segment(AT[s], AT[t], color="ink", width=0.7)
    for s, p in AT.items():
        w = 0.24 * len(s) + 0.3
        b.polygon([(p[0] - w, p[1] - 0.36), (p[0] + w, p[1] - 0.36), (p[0] + w, p[1] + 0.36), (p[0] - w, p[1] + 0.36)],
                  fill="white", color="accent" if Z[s] else "ink", width=1.3 if Z[s] else 0.6)
        b.label(p, r"\text{" + s + "}", pos="center", size="scriptsize")
        b.label((p[0] + w + 0.1, p[1]), str(Z[s]), pos="right", size="footnotesize", color="accent" if Z[s] else "ink")
