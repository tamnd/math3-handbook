"""G17, Chapter 11, fig:spcc-hyperplanes.

A plane complex of nine squares and one more edge. Five squares meet in the vertex 0, and each other inner vertex has four
squares, so the complex is a CAT(0) space. The program follows the opposite sides from square to square. This gives the
hyperplanes and the hyperplanes that a path crosses.
"""

import math

from mhb.figlib import WIDE, figure
from mhb.figlib.tikz import tint

U = [(math.cos(math.radians(18 + 72 * i)), math.sin(math.radians(18 + 72 * i))) for i in range(5)]


def at(*steps):
    """The vertex with these steps, as a pair of rounded numbers; the numbers of the steps are 0 to 4."""
    return tuple(round(sum(U[i][k] for i in steps), 6) + 0.0 for k in (0, 1))


SQUARES = [(at(), at(i), at(i, (i + 1) % 5), at((i + 1) % 5)) for i in range(5)]
for m in (0, 2):
    for n in ((m + 1) % 5, (m - 1) % 5):
        SQUARES.append((at(m), at(m, m), at(m, m, n), at(m, n)))
Y = at(2, 2, 3)
END = (round(Y[0] - 0.95, 6), round(Y[1] - 0.1, 6))
EDGES = {frozenset(p) for s in SQUARES for p in zip(s, s[1:] + s[:1])} | {frozenset((Y, END))}
assert len(SQUARES) == 9 and len({v for e in EDGES for v in e}) - len(EDGES) + len(SQUARES) == 1

# the vertices with a full turn of squares around them have degree at least 4
for vertex in {v for e in EDGES for v in e}:
    edges = [e for e in EDGES if vertex in e]
    if all(sum(e <= set(s) for s in SQUARES) == 2 for e in edges):
        assert len(edges) >= 4

WALL = {}
for edge in sorted(EDGES, key=lambda e: sorted(e)):
    if edge not in WALL:
        number, todo = len(set(WALL.values())), [edge]
        WALL[edge] = number
        while todo:
            now = todo.pop()
            for s in SQUARES:
                for t in range(4):
                    if frozenset((s[t], s[(t + 1) % 4])) == now:
                        other = frozenset((s[(t + 2) % 4], s[(t + 3) % 4]))
                        if other not in WALL:
                            WALL[other] = number
                            todo.append(other)

THICK = [at(0, 0, 4), at(0, 4), at(4), at(4, 3), at(3), at(3, 2), at(3, 2, 2), END]
DASHED = [at(0, 0, 4), at(0, 0), at(0, 0, 1), at(0, 1), at(1), at(1, 2), at(2), at(2, 2), at(2, 2, 3), END]


def crossed(path):
    return [WALL[frozenset(e)] for e in zip(path, path[1:])]


assert len(crossed(THICK)) == 7 == len(set(crossed(THICK)))
assert len(crossed(DASHED)) == 9 and sorted(crossed(DASHED).count(k) for k in set(crossed(DASHED)))[-2:] == [1, 2]
assert len(set(WALL.values())) == 8
ALT = ("Nine quadrilaterals in the plane. Five of them meet in the middle, and two more lie at the right and two at the "
       "left end. One more edge ends in y at the left. Coloured lines run through the squares from side to side. A "
       "thick path from x at the right to y runs below, and a dashed path runs above. The dashed path crosses the line "
       "through the four upper squares twice.")


def mid(e):
    p, q = tuple(e)
    return ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)


@figure("g17-spcc-hyperplanes", size=(WIDE, 2.55), alt=ALT)
def hyperplanes(c):
    c.view(-3.65, 2.75, -1.75, 1.75)
    for s in SQUARES:
        c.path(list(s), color="muted", width=0.7, closed=True, fill=tint("muted", 0.9))
    colors = ["series1", "series2", "series3", "series4", "series5", "series3", "series2", "series1"]
    order = {}
    for s in SQUARES:
        centre = (sum(p[0] for p in s) / 4, sum(p[1] for p in s) / 4)
        for t in (0, 1):
            one, two = frozenset((s[t], s[t + 1])), frozenset((s[t + 2], s[(t + 3) % 4]))
            assert WALL[one] == WALL[two]
            k = order.setdefault(WALL[one], len(order))
            c.path([mid(one), centre, mid(two)], color=colors[k], width=1.5, dash="solid" if k < 5 else "dotted")
    c.path(THICK, color="ink", width=2.4)
    shift = [(p[0], p[1] + (0.09 if i >= len(DASHED) - 2 else 0)) for i, p in enumerate(DASHED)]
    c.path(shift, color="ink", width=1.6, dash="dashed")
    c.path([(mid((Y, END))[0], mid((Y, END))[1] - 0.17), (mid((Y, END))[0], mid((Y, END))[1] + 0.25)], color="series1",
           width=1.5, dash="dotted")
    c.point(THICK[0], "x", pos="right", r=2.4)
    c.point(END, "y", pos="left", r=2.4)
