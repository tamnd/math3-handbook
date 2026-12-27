"""C7, Chapter 12, fig:trsp-one-tree. Two one-trees of six towns: without prices, and with prices at D and H.

The program finds all cheapest one-trees with the special town G by trying all spanning trees. It checks the bounds 28
and 32, the degrees, that CD and CH cost the same in round 3, and that 32 is the length of a best tour."""

from itertools import combinations, permutations

from mhb.figlib import FULL, figure

TOWN = {"C": (5, 1), "D": (6, 5), "E": (3, 6), "F": (9, 2), "G": (8, 7), "H": (0, 5)}
DIST = {"CD": 5, "CE": 9, "CF": 5, "CG": 9, "CH": 9, "DE": 4, "DF": 10, "DG": 4, "DH": 8, "EF": 14, "EG": 8, "EH": 4,
        "FG": 6, "FH": 14, "GH": 12}
REST = "CDEFH"


def spanning(T):
    seen = {"C"}
    for _ in REST:
        seen |= {w for e in T if set(e) & seen for w in e}
    return len(seen) == 5


def cheapest(price):
    cost = {e: d + price.get(e[0], 0) + price.get(e[1], 0) for e, d in DIST.items()}
    trees = [T + S for T in combinations([e for e in DIST if "G" not in e], 4) if spanning(T)
             for S in combinations([e for e in DIST if "G" in e], 2)]
    best = min(sum(cost[e] for e in T) for T in trees)
    return best - 2 * sum(price.values()), [set(T) for T in trees if sum(cost[e] for e in T) == best], cost


PRICE = {"D": 2, "H": -2}
FIRST, SECOND = {"DE", "EH", "CD", "CF", "DG", "FG"}, {"EH", "CF", "DE", "CH", "DG", "FG"}
bound, trees, _ = cheapest({})
assert bound == 28 and FIRST in trees
deg = lambda T, v: sum(v in e for e in T)
assert [deg(FIRST, v) for v in "CDEFGH"] == [2, 3, 2, 2, 2, 1]
bound, trees, cost = cheapest(PRICE)
assert bound == 32 and len(trees) == 2 and FIRST in trees and SECOND in trees and cost["CD"] == cost["CH"] == 7
assert all(deg(SECOND, v) == 2 for v in TOWN) and sum(DIST[e] for e in SECOND) == 32
tours = [sum(DIST["".join(sorted(p))] for p in zip("C" + "".join(t), "".join(t) + "C")) for t in permutations("DEFGH")]
assert min(tours) == 32

ALT = ("The six towns C to H twice, with the lengths of the drawn edges. (a) The edges DE, EH, CD, CF, DG and FG, 28 km. "
       "Three edges meet in D, and H has one edge. (b) The edge CD is replaced by the edge CH of length 9, and the six "
       "edges form a round trip of 32 km. The price is 2 at D, -2 at H and 0 at the other towns.")
POS = {"C": "below", "D": "right", "E": "above", "F": "right", "G": "above", "H": "above"}
AT = {"C": "above", "D": "below", "E": "below", "F": "below", "G": "right", "H": "below"}


@figure("c7-trsp-one-tree", size=(FULL, 2.4), panels=2, alt=ALT)
def one_tree(*cs):
    for c, T, price, name in zip(cs, (FIRST, SECOND), (None, PRICE), ("no prices, 28 km", "with prices, 32 km")):
        for e in sorted(T):
            p, q = TOWN[e[0]], TOWN[e[1]]
            new = e == "CH"
            c.segment(p, q, color="second" if new else "accent", width=1.8, dash="dashed" if new else "solid")
            c.label(((p[0] + q[0]) / 2, (p[1] + q[1]) / 2), str(DIST[e]), pos="center", size="scriptsize", halo=True)
        for v, p in TOWN.items():
            tag = v if price is None else rf"{v}\,({price.get(v, 0)})"
            c.point(p, tag, pos=POS[v], r=2.2)
        c.caption = name
