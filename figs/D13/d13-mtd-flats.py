"""D13, Chapter 8, fig:mtd-flats. The flats of the cycle matroid of K4, by rank. Checked by the rank function
r(A) = 4 - (number of components of (V, A)): there are 1, 6, 7 and 1 flats of ranks 0, 1, 2 and 3; the flats of
rank 2 are the four triangles and the three pairs of opposite edges; each flat of rank 1 is covered by exactly
three flats of rank 2, and each flat of rank 2 by E."""

from itertools import combinations

from mhb.figlib import figure

V = [1, 2, 3, 4]
E = [(1, 2), (3, 4), (1, 3), (2, 4), (1, 4), (2, 3)]


def rank(A):
    parent = {v: v for v in V}

    def find(v):
        while parent[v] != v:
            v = parent[v]
        return v
    r = 0
    for u, v in A:
        ru, rv = find(u), find(v)
        if ru != rv:
            parent[ru] = rv
            r += 1
    return r


FLATS = [frozenset(A) for k in range(7) for A in combinations(E, k)
         if all(rank(set(A) | {x}) > rank(A) for x in E if x not in A)]
BY = {k: [F for F in FLATS if rank(F) == k] for k in range(4)}
assert [len(BY[k]) for k in range(4)] == [1, 6, 7, 1]
TRI = [F for F in BY[2] if len(F) == 3]
PAIRS = [F for F in BY[2] if len(F) == 2]
assert len(TRI) == 4 and len(PAIRS) == 3
assert all(not set(a) & set(b) for F in PAIRS for a, b in [tuple(F)])
COVERS = [(F, G) for k in range(3) for F in BY[k] for G in BY[k + 1] if F < G]
assert all(sum(1 for F2, G in COVERS if F2 == F) == 3 for F in BY[1])
assert all((F, BY[3][0]) in COVERS for F in BY[2])

ROW1 = [frozenset({x}) for x in E]
ROW2 = [frozenset({(1, 2), (1, 3), (2, 3)}), frozenset({(1, 2), (3, 4)}), frozenset({(1, 2), (1, 4), (2, 4)}),
        frozenset({(1, 3), (2, 4)}), frozenset({(1, 3), (1, 4), (3, 4)}), frozenset({(1, 4), (2, 3)}),
        frozenset({(2, 3), (2, 4), (3, 4)})]
assert set(ROW1) == set(BY[1]) and set(ROW2) == set(BY[2])
ROWS = [BY[0], ROW1, ROW2, BY[3]]

S = 0.42                       # the side of an icon
DX, DY = 0.78, 1.05
CORNER = {1: (0, 0), 2: (S, 0), 3: (S, S), 4: (0, S)}


def place():
    at = {}
    for k, row in enumerate(ROWS):
        x0 = -(len(row) - 1) * DX / 2
        for i, F in enumerate(row):
            at[F] = (x0 + i * DX, k * DY)
    return at


ALT = ("Fifteen small copies of K4, each drawn as a square with its two diagonals, in four rows. In each copy the "
       "edges of one flat are thick and the other edges are thin and grey. Bottom row: one copy with no thick edge. "
       "Second row: six copies, each with one thick edge. Third row: seven copies, four with a thick triangle and "
       "three with two thick opposite edges (two opposite sides of the square, or the two diagonals). Top row: one "
       "copy with all six edges thick. Thin lines join each copy to the copies in the next row up whose flat "
       "contains its flat: the bottom copy to all six, each copy of the second row to three, and each copy of the "
       "third row to the top one.")


@figure("d13-mtd-flats", size=(5.0, 2.9), aspect="equal", alt=ALT)
def flats(c):
    at = place()
    for F, G in COVERS:
        (x0, y0), (x1, y1) = at[F], at[G]
        c.segment((x0 + S / 2, y0 + S + 0.05), (x1 + S / 2, y1 - 0.05), color="muted", width=0.4)
    for F, (x0, y0) in at.items():
        for u, v in E:
            p = (x0 + CORNER[u][0], y0 + CORNER[u][1])
            q = (x0 + CORNER[v][0], y0 + CORNER[v][1])
            if (u, v) in F:
                c.segment(p, q, color="accent", width=1.5)
            else:
                c.segment(p, q, color="light", width=0.5)
        for v in V:
            c.point((x0 + CORNER[v][0], y0 + CORNER[v][1]), r=0.9)
    for k in range(4):
        c.text((-(len(ROW2) - 1) * DX / 2 - 0.55, k * DY + S / 2), f"rank {k}", pos="left", size="footnotesize")
