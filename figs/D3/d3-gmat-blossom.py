"""D3, Chapter 2, fig:gmat-blossom. The search meets a blossom.

The graph has the stem r u b, the 5-cycle b c1 c2 c3 c4 and the path c1 h g f; M = {ub, c1c2, c3c4, hg}, and r
and f are free. The method: the program runs the forest search of alg:gmat-blossom, with a queue, from the free
vertices r and f. It checks that the first event is the edge c2 c3 between two even vertices of the tree of r: a
blossom with base b. After the blossom is shrunk, c1 is even, and the edge c1 h joins the two trees.
"""

from mhb.figlib import WIDE, figure, style

EDGES = [("r", "u"), ("u", "b"), ("b", "c_1"), ("c_1", "c_2"), ("c_2", "c_3"), ("c_3", "c_4"), ("c_4", "b"),
         ("c_1", "h"), ("h", "g"), ("g", "f")]
M = [("u", "b"), ("c_1", "c_2"), ("c_3", "c_4"), ("h", "g")]
ADJ = {}
for x, y in EDGES:
    ADJ.setdefault(x, []).append(y)
    ADJ.setdefault(y, []).append(x)
MATE = {x: y for e in M for x, y in (e, e[::-1])}


def search():
    """The forest search up to its first event; the event and the labels at that moment."""
    root, even, queue = {"r": "r", "f": "f"}, {"r", "f"}, ["r", "f"]
    while queue:
        x = queue.pop(0)
        for y in ADJ[x]:
            if MATE.get(x) == y:
                continue
            if y in even:
                return ("augment" if root[y] != root[x] else "blossom", x, y), root, even
            if y not in root:
                z = MATE[y]
                root[y] = root[z] = root[x]
                even.add(z)
                queue.append(z)
    return None, root, even


EVENT, ROOT, EVEN = search()
assert EVENT == ("blossom", "c_2", "c_3")
assert {v for v in ROOT if ROOT[v] == "r"} == {"r", "u", "b", "c_1", "c_2", "c_3", "c_4"}
assert EVEN == {"r", "f", "b", "c_2", "c_3", "h"}

POS = {"r": (-2.6, 0.0), "u": (-1.85, 0.0), "b": (-1.1, 0.0), "c_1": (-0.41, 0.95), "c_2": (0.71, 0.59),
       "c_3": (0.71, -0.59), "c_4": (-0.41, -0.95), "h": (0.35, 1.6), "g": (1.15, 1.6), "f": (1.95, 1.6)}
MK = {frozenset(e) for e in M}

ALT = ("A path r, u, b on the left leads into a pentagon b, c1, c2, c3, c4, which is shaded. From c1 a path c1, h, "
       "g, f runs to the upper right. Thick lines are the matching edges ub, c1c2, c3c4 and hg. Even vertices are "
       "filled dots and odd vertices hollow. The edge c2c3 between two even vertices is drawn in color.")


@figure("d3-gmat-blossom", size=(WIDE * 0.7, 1.9), alt=ALT)
def blossom(c):
    c.region([POS[v] for v in ("b", "c_1", "c_2", "c_3", "c_4")], color="series2")
    for x, y in EDGES:
        if (x, y) == ("c_2", "c_3"):
            continue
        c.segment(POS[x], POS[y], width=style.CURVE * 1.8 if frozenset((x, y)) in MK else style.VECTOR)
    c.segment(POS["c_2"], POS["c_3"], color="series1", width=style.CURVE)
    for v, p in POS.items():
        c.point(p, v, pos="auto", hollow=v in ROOT and v not in EVEN, r=2.4)
