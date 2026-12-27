"""C7, Chapter 4, fig:fcut-contraction. A run of random contractions that finds the best cut of the map.

The program contracts the six roads one after the other, computes the sums of the capacities after three and after six
contractions, and checks that the last cut is the one around D, F and G with the capacity 3."""

from mhb.figlib import FULL, figure

TOWN = {"A": (0, 0), "B": (2, 3), "C": (5, 1), "D": (6, 5), "E": (3, 6), "F": (9, 2), "G": (8, 7), "H": (0, 5)}
ROAD = {"AB": 2, "AC": 4, "AH": 3, "BC": 1, "BE": 5, "BH": 5, "CD": 1, "CF": 1, "DE": 1, "DG": 3, "EH": 3, "FG": 4}
assert sum(ROAD.values()) == 33
RUN = ["BE", "FG", "AC", "BH", "DG", "AB"]


def contract(roads):
    """The groups of towns after the contractions, and the capacity between each two groups."""
    group = {v: v for v in TOWN}
    for x, y in roads:
        assert group[x] != group[y]
        both = "".join(sorted(group[x] + group[y]))
        group |= dict.fromkeys(both, both)
    sums = {}
    for r, u in ROAD.items():
        key = tuple(sorted((group[r[0]], group[r[1]])))
        if key[0] != key[1]:
            sums[key] = sums.get(key, 0) + u
    return set(group.values()), sums


FIVE, SUM5 = contract(RUN[:3])
TWO, SUM2 = contract(RUN)
assert FIVE == {"BE", "FG", "AC", "D", "H"} and TWO == {"ABCEH", "DFG"}
assert SUM5 == {("AC", "BE"): 3, ("AC", "H"): 3, ("AC", "D"): 1, ("AC", "FG"): 1, ("BE", "H"): 8, ("BE", "D"): 1,
                ("D", "FG"): 3}
assert SUM2 == {("ABCEH", "DFG"): 3}
THICK = {"CD", "CF", "DE"}
assert not THICK & set(RUN)

ALT = ("Three graphs. Left: the map with the capacities AB 2, AC 4, AH 3, BC 1, BE 5, BH 5, CD 1, CF 1, DE 1, DG 3, EH 3 and FG 4, "
       "where CD, CF and DE are thick. Middle: the five vertices AC, BE, D, FG and H with the capacities AC to BE 3, AC to H 3, AC "
       "to D 1, AC to FG 1, BE to H 8, BE to D 1 and D to FG 3. The three edges with 1 are thick. Right: the two vertices ABCEH "
       "and DFG, joined by one thick edge with 3.")
P5 = {"AC": (2.7, 0.6), "BE": (3.0, 4.7), "D": (6.0, 5.4), "FG": (8.4, 3.0), "H": (0, 4.2)}
P2 = {"ABCEH": (2.0, 3.2), "DFG": (7.2, 3.8)}
POS = {"A": "below", "B": "below right", "C": "below", "D": "right", "E": "above", "F": "below", "G": "above", "H": "above"}


def number(c, p, q, text):
    m = ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)
    c.circle(m, 0.36, color="white", fill="white", width=0.2)
    c.label(m, text, pos="center", size="scriptsize")


def edge(c, p, q, thick):
    c.segment(p, q, color="accent" if thick else "ink", width=2.0 if thick else 0.7)


@figure("c7-fcut-contraction", size=(FULL, 1.75), panels=3, share=True, alt=ALT)
def contraction(a, b, c):
    for r in ROAD:
        edge(a, TOWN[r[0]], TOWN[r[1]], r in THICK)
    for r, u in ROAD.items():
        number(a, TOWN[r[0]], TOWN[r[1]], str(u))
    for v, p in TOWN.items():
        a.point(p, v, pos=POS[v], r=1.8, size="scriptsize")
    a.caption = "no contraction"
    for panel, where, sums, r in ((b, P5, SUM5, 0.62), (c, P2, SUM2, 1.25)):
        for (x, y), u in sums.items():
            crossing = {e for e in THICK if (e[0] in x and e[1] in y) or (e[0] in y and e[1] in x)}
            edge(panel, where[x], where[y], bool(crossing))
        for (x, y), u in sums.items():
            number(panel, where[x], where[y], str(u))
        for v, p in where.items():
            panel.circle(p, r, color="ink", fill="white", width=0.7)
            panel.label(p, r"\mathrm{" + v + "}", pos="center", size="scriptsize")
    b.caption = "contracted: " + ", ".join(RUN[:3])
    c.caption = "then: " + ", ".join(RUN[3:])
