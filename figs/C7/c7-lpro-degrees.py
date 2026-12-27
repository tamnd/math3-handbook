"""C7, Chapter 10, fig:lpro-degrees. The degrees of the active components in a forest.

The program checks that the graph is a tree, that each passive component has the degree 2 and that the five active
components have the sum of degrees 8 = 2 * 5 - 2."""

from mhb.figlib import WIDE, figure

ACTIVE = {"a": (0, 0), "b": (3, 1), "c": (6.0, 0), "d": (9, 1), "e": (3, -1.1)}
PASSIVE = {"p": (1.5, 1), "q": (7.5, 1)}
EDGE = ["ap", "pb", "bc", "cq", "qd", "be"]
P = ACTIVE | PASSIVE
deg = {v: sum(v in e for e in EDGE) for v in P}
seen, more = {"a"}, True
while more:
    new = {w for e in EDGE for w in e if set(e) & seen} - seen
    seen, more = seen | new, bool(new)
assert seen == set(P) and len(EDGE) == len(P) - 1
assert all(deg[v] == 2 for v in PASSIVE) and sum(deg[v] for v in ACTIVE) == 8 == 2 * len(ACTIVE) - 2
assert [deg[v] for v in "abcde"] == [1, 3, 2, 1, 1]

ALT = ("A tree with five filled circles and two empty squares. A circle of the degree 1 is joined to a square, and this "
       "square to a circle of the degree 3. This circle is also joined to a circle of the degree 1 below it and to a "
       "circle of the degree 2. The latter is joined to a second square, and this square to a circle of the degree 1. "
       "Each square has the degree 2.")
POS = {"a": "left", "b": "above", "c": "below", "d": "right", "e": "left", "p": "above", "q": "above"}


@figure("c7-lpro-degrees", size=(WIDE, 1.25), alt=ALT)
def degrees(c):
    for e in EDGE:
        c.segment(P[e[0]], P[e[1]], color="muted", width=1.0)
    for v in ACTIVE:
        c.point(P[v], str(deg[v]), pos=POS[v], color="accent", lcolor="ink", r=4.0)
    for v, (x, y) in PASSIVE.items():
        h = 0.17
        c.polygon([(x - h, y - h), (x + h, y - h), (x + h, y + h), (x - h, y + h)], fill="white", width=1.0)
        c.label((x, y), str(deg[v]), pos=POS[v], gap=7)
