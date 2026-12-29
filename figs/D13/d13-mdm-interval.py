"""D13, Chapter 10, fig:mdm-interval. The lattice of flats of M(K_4) with the interval above the flat {14}.
Checked: the flats of M(K_4), computed from the rank function, are the fifteen sets drawn; the drawn lines are
exactly the cover relations; the thick flats are exactly the flats that contain the edge 14, and removing 14 from
them gives the five flats of M(K_4) / 14."""

from itertools import combinations

from mhb.figlib import figure

E = ["12", "13", "14", "23", "24", "34"]


def rank(edges):
    parent = {}

    def find(v):
        while parent.get(v, v) != v:
            v = parent[v]
        return v
    r = 0
    for x in edges:
        a, b = find(x[0]), find(x[1])
        if a != b:
            parent[a] = b
            r += 1
    return r


def closure(s):
    return frozenset(x for x in E if rank(list(s) + [x]) == rank(s))


FLATS = {closure(s) for k in range(7) for s in combinations(E, k)}
assert sorted(len([f for f in FLATS if rank(f) == k]) for k in range(4)) == [1, 1, 6, 7]

# names and places of the drawn flats
NODES = {
    "": (0.0, 0.0),
    "12": (-2.5, 1.0), "13": (-1.5, 1.0), "23": (-0.5, 1.0), "14": (0.5, 1.0), "24": (1.5, 1.0), "34": (2.5, 1.0),
    "123": (-3.0, 2.0), "12|34": (-2.0, 2.0), "124": (-1.0, 2.0), "14|23": (0.0, 2.0), "134": (1.0, 2.0),
    "13|24": (2.0, 2.0), "234": (3.0, 2.0),
    "E": (0.0, 3.0),
}


def edges_of(name):
    if name == "":
        return frozenset()
    if name == "E":
        return frozenset(E)
    if "|" in name:
        return frozenset(name.split("|"))
    if len(name) == 2:
        return frozenset([name])
    return frozenset(a + b for a, b in combinations(name, 2))


SET = {n: edges_of(n) for n in NODES}
assert set(SET.values()) == FLATS
COVERS = [(a, b) for a in NODES for b in NODES if SET[a] < SET[b] and rank(SET[b]) == rank(SET[a]) + 1]
assert len(COVERS) == 6 + 18 + 7
THICK = {n for n in NODES if "14" in SET[n]}
assert THICK == {"14", "124", "134", "14|23", "E"}
contracted = {SET[n] - {"14"} for n in THICK}
assert contracted == {frozenset(), frozenset({"12", "24"}), frozenset({"13", "34"}), frozenset({"23"}),
                      frozenset(set(E) - {"14"})}

TEX = {"": r"\emptyset", "E": "E"}
GAP = 0.2

ALT = ("A Hasse diagram with four rows. Bottom: the empty set. Second row: the six edges 12, 13, 23, 14, 24, 34. "
       "Third row: the seven flats 123, 12|34, 124, 14|23, 134, 13|24, 234. Top: E. Lines join each flat to the "
       "flats that cover it. The flats 14, 124, 14|23, 134 and E and the lines between them are thick.")


@figure("d13-mdm-interval", size=(4.2, 2.1), aspect="equal", alt=ALT)
def interval(ax):
    for a, b in COVERS:
        p, q = NODES[a], NODES[b]
        dx, dy = q[0] - p[0], q[1] - p[1]
        s = GAP / dy
        p2 = (p[0] + s * dx, p[1] + GAP)
        q2 = (q[0] - s * dx, q[1] - GAP)
        thick = a in THICK and b in THICK
        ax.segment(p2, q2, color="accent" if thick else "light", width=1.6 if thick else 0.7)
    for n, p in NODES.items():
        text = TEX.get(n, n.replace("|", r" \mid "))
        ax.label(p, text, pos="center", gap=0.0, color="accent" if n in THICK else "ink")
