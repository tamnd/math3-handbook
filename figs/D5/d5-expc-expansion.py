"""D5, Chapter 12, fig:expc-expansion. Four positions of degree 3, with 9 neighbours of which 6 are unique."""

from mhb.figlib import FULL, figure

EDGES = {0: (0, 1, 2), 1: (2, 3, 4), 2: (4, 5, 6), 3: (6, 7, 8)}
DEGREE = [sum(j in a for a in EDGES.values()) for j in range(9)]
assert DEGREE.count(1) == 6 and DEGREE.count(2) == 3 and sum(DEGREE) == 12

ALT = ("Four filled dots in a row below and nine small circles in a row above. Each dot is joined to three circles. Six "
       "circles are double and have one edge. Three circles are single and have two edges.")


@figure("d5-expc-expansion", size=(0.9 * FULL, 1.75), alt=ALT)
def draw(c):
    def low(i):
        return (2 * i + 1, 0)

    for i, a in EDGES.items():
        for j in a:
            c.segment(low(i), (j, 2.2), color="accent" if DEGREE[j] == 1 else "ink", width=0.9)
    for i in EDGES:
        c.point(low(i), r=3.4)
    for j in range(9):
        c.circle((j, 2.2), 0.19, fill="white", color="accent" if DEGREE[j] == 1 else "ink", width=0.9)
        if DEGREE[j] == 1:
            c.circle((j, 2.2), 0.11, color="accent", width=0.9)
        c.label((j, 2.39), str(DEGREE[j]), pos="above", size="footnotesize", gap=2,
                color="accent" if DEGREE[j] == 1 else "ink")
    c.label((-0.4, 0), "S", pos="left", gap=2)
    c.label((-0.4, 2.2), "N(S)", pos="left", gap=2)
