"""G26, Chapter 4, fig:fltc-lattice. The face lattice of the square pyramid.

The pyramid has the base 1234 and the apex 5. A face is given by its set of vertices. The program lists the faces in
rows by dimension, checks the row sizes 1, 5, 8, 5, 1, checks that each face of a row lies in a face of the next row
exactly when its set of vertices is a subset, and checks that the interval from the apex to the pyramid has 10
elements in rows of 1, 4, 4, 1, as the face lattice of a square has.
"""

from mhb.figlib import FULL, figure

BASE = [frozenset(s) for s in ({1, 2}, {2, 3}, {3, 4}, {1, 4})]
ROWS = [
    [frozenset()],
    [frozenset({i}) for i in range(1, 6)],
    BASE + [frozenset({i, 5}) for i in range(1, 5)],
    [frozenset({1, 2, 3, 4})] + [e | {5} for e in BASE],
    [frozenset(range(1, 6))],
]
assert [len(r) for r in ROWS] == [1, 5, 8, 5, 1]

# The faces of the pyramid, from its facets by intersection, are exactly the sets in the rows.
facets = ROWS[3]
faces = {frozenset(range(1, 6))}
todo = list(facets)
while todo:
    g = todo.pop()
    if g not in faces:
        faces.add(g)
        todo.extend(g & h for h in facets)
assert faces == {g for r in ROWS for g in r}

LINKS = [(k, a, b) for k in range(4) for a in ROWS[k] for b in ROWS[k + 1] if a < b]
assert len(LINKS) == 5 + 16 + 16 + 5

APEX = frozenset({5})
INTERVAL = {g for r in ROWS for g in r if APEX <= g}
assert len(INTERVAL) == 10
assert [sum(1 for g in r if g in INTERVAL) for r in ROWS] == [0, 1, 4, 4, 1]

DY = 1.15
GAP = 0.24


def place():
    pos = {}
    for k, row in enumerate(ROWS):
        step = 1.0 if len(row) == 8 else 1.5
        x0 = 3.5 - step * (len(row) - 1) / 2
        for i, g in enumerate(row):
            pos[g] = (x0 + step * i, k * DY)
    return pos


POS = place()


def name(g):
    if not g:
        return "\\varnothing"
    if len(g) == 5:
        return "P"
    return "".join(str(i) for i in sorted(g))


ALT = ("A diagram in five rows. The bottom row holds the empty set, the next row the five vertices 1 to 5, the middle "
       "row the eight edges 12, 23, 34, 14, 15, 25, 35, 45, the next row the five facets 1234, 125, 235, 345, 145, "
       "and the top row the pyramid P. Lines join each face to the faces of the next row that contain it. The apex 5, "
       "the four edges and four triangles that contain it, the pyramid P and the lines between them are drawn in "
       "colour and thick.")


@figure("g26-fltc-lattice", size=(FULL, 3.0), alt=ALT)
def lattice(c):
    c.view(-0.5, 7.5, -0.35, 4 * DY + 0.35)
    for k, a, b in LINKS:
        (xa, ya), (xb, yb) = POS[a], POS[b]
        mark = a in INTERVAL and b in INTERVAL
        c.segment((xa, ya + GAP), (xb, yb - GAP), color="accent" if mark else "muted", width=1.2 if mark else 0.5)
    for g, p in POS.items():
        c.label(p, name(g), pos="center", color="accent" if g in INTERVAL else "ink")
