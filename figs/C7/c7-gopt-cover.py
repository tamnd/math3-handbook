"""C7, Chapter 1, fig:gopt-cover. A vertex cover from a maximal matching, and a smallest vertex cover of the map.

The program checks that BE, AC, FG is a maximal matching whose ends cover all roads, that A, B, C, E, G is a cover, and
that no four towns are a cover."""

from itertools import combinations

from mhb.figlib import FULL, figure

TOWN = {"A": (0, 0), "B": (2, 3), "C": (5, 1), "D": (6, 5), "E": (3, 6), "F": (9, 2), "G": (8, 7), "H": (0, 5)}
ROAD = ["BE", "BH", "DE", "DG", "EH", "AB", "AH", "BC", "CD", "CF", "AC", "FG"]
M = ["BE", "AC", "FG"]
covers = lambda S: all(set(r) & set(S) for r in ROAD)
assert len(set("".join(M))) == 6 and covers("".join(M))
assert covers("ABCEG") and not any(covers(S) for S in combinations(TOWN, 4))

ALT = ("Two copies of the map of the eight towns. Left: the roads BE, AC and FG are thick, and their ends A, B, C, E, F "
       "and G are filled squares; D and H are hollow dots. Right: the towns A, B, C, E and G are filled squares; D, F "
       "and H are hollow dots. In both maps each road has at least one end that is a square.")
POS = {"A": "below", "B": "below right", "C": "below", "D": "above left", "E": "above", "F": "right", "G": "above",
       "H": "above"}


@figure("c7-gopt-cover", size=(FULL, 2.2), panels=2, alt=ALT)
def cover(*cs):
    for c, thick, S in zip(cs, (M, []), ("ABCEFG", "ABCEG")):
        for r in ROAD:
            on = r in thick
            c.segment(TOWN[r[0]], TOWN[r[1]], color="accent" if on else "muted", width=2.0 if on else 0.7)
        for v, (x, y) in TOWN.items():
            if v in S:
                h = 0.21
                c.polygon([(x - h, y - h), (x + h, y - h), (x + h, y + h), (x - h, y + h)], fill="ink", width=0.4)
                c.label((x, y), v, pos=POS[v], gap=5)
            else:
                c.point((x, y), v, pos=POS[v], hollow=True, r=2.2)
