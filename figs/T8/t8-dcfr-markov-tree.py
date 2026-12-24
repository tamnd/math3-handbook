"""T8, Chapter 2, fig:dcfr-markov-tree. Five levels of the tree of Markov triples from (1, 2, 5) on.

A triple x < y < z has the children (x, z, 3xz - y) and (y, z, 3yz - x). The program checks the equation, that all triples
are different, that the smaller neighbor of a child is its parent, and the Fibonacci and Pell numbers at the two edges.
"""

from mhb.figlib import FULL, figure


def children(t):
    x, y, z = t
    return [(x, z, 3 * x * z - y), (y, z, 3 * y * z - x)]


LEVELS = [[(1, 2, 5)]]
while len(LEVELS) < 5:
    LEVELS.append([u for t in LEVELS[-1] for u in children(t)])
ALL = [t for lev in LEVELS for t in lev]
assert len(ALL) == 31 == len(set(ALL)) and all(x * x + y * y + z * z == 3 * x * y * z and x < y < z for x, y, z in ALL)
for t in ALL[:15]:
    for x, y, z in children(t):
        assert tuple(sorted((x, y, 3 * x * y - z))) == t
FIB, PELL = [1, 1], [0, 1]
while len(FIB) < 13:
    FIB.append(FIB[-1] + FIB[-2])
    PELL.append(2 * PELL[-1] + PELL[-2])
assert [lev[0][2] for lev in LEVELS] == [FIB[k] for k in (4, 6, 8, 10, 12)] == [5, 13, 34, 89, 233]
LOW = [(1, 2, 5)]
while len(LOW) < 5:
    LOW.append(next(u for u in children(LOW[-1]) if 2 in u and 1 not in u))
assert [t[2] for t in LOW] == [PELL[k] for k in (3, 5, 7, 9, 11)] == [5, 29, 169, 985, 5741]

ALT = ("A binary tree that grows to the right from (1, 2, 5). The next levels are (1, 5, 13) and (2, 5, 29), then (1, 13, "
       "34), (5, 13, 194), (2, 29, 169), (5, 29, 433), then eight and then sixteen triples. The upper edge has the largest "
       "entries 5, 13, 34, 89, 233.")


@figure("t8-dcfr-markov-tree", size=(FULL, 3.4), aspect="auto", alt=ALT)
def plot(c):
    xs = [0, 1.45, 3.1, 5.0, 7.2]
    c.view(-0.75, 9.6, -0.4, 15.6)
    pos = {}
    for d, lev in enumerate(LEVELS):
        n = len(lev)
        for i, t in enumerate(lev):
            pos[t] = (xs[d], 15.2 - 15.2 * (i + 0.5) / n)
    edge = {lev[0] for lev in LEVELS} | set(LOW)
    for lev in LEVELS[:-1]:
        for t in lev:
            for u in children(t):
                both = t in edge and u in edge
                c.segment(pos[t], pos[u], color="series1" if both else "muted", width=1.0 if both else 0.5)
    for d, lev in enumerate(LEVELS):
        for x, y, z in lev:
            c.label(pos[(x, y, z)], rf"({x}, {y}, \mathbf{{{z}}})", pos="right" if d == 4 else "center", halo=True,
                    size="tiny" if d == 4 else "scriptsize", gap=2)
