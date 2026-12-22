"""A10, Chapter 11, fig:tria-octahedron. The octahedron of two composable morphisms.

The program takes the twelve morphisms as edges, finds the eight faces, and checks that four of them are the
triangles u, v, vu and f, that the other four are the commuting ones, and that the two kinds alternate.
"""

from itertools import combinations

from mhb.figlib import FULL, figure

EDGES = {("X", "Y"): "u", ("Y", "Z"): "v", ("X", "Z"): "vu", ("Y", "P"): "i", ("P", "X"): "p", ("Z", "Q"): "j",
         ("Q", "Y"): "q", ("Z", "R"): "k", ("R", "X"): "r", ("P", "R"): "f", ("R", "Q"): "g", ("Q", "P"): "i[1]q"}
SHIFT = {("P", "X"), ("Q", "Y"), ("R", "X"), ("Q", "P")}
JOINED = {frozenset(e) for e in EDGES}
FACES = [frozenset(t) for t in combinations("XYZPQR", 3) if all(frozenset(e) in JOINED for e in combinations(t, 2))]


def cyclic(face):
    """A triangle X -> Y -> Z -> X[1] goes around, and the other faces do not."""
    return all(sum(e[0] == v and e[1] in face for e in EDGES) == 1 for v in face)


GOOD = {f for f in FACES if cyclic(f)}
assert len(EDGES) == 12 and len(FACES) == 8
assert GOOD == {frozenset("XYP"), frozenset("YZQ"), frozenset("XZR"), frozenset("PRQ")}
assert all(len(f & g) == 1 for f, g in combinations(GOOD, 2))        # two of them have one corner in common
assert all(sum(e <= f for f in GOOD) == 1 for e in JOINED)           # each edge is in exactly one of them

ALT = ("An octahedron with the corners Y at the top, R at the bottom, X on the left, Q on the right, Z in front and P "
       "at the back. Its twelve edges are the arrows u, v, vu, i, p, j, q, k, r, f, g and i[1]q. The four faces XYP, "
       "YZQ, XZR and PRQ are colored. The arrows p, q, r and i[1]q have a small cross stroke.")
AT = {"X": (-3.0, 0.15), "Q": (3.0, -0.15), "Z": (0.85, -0.75), "P": (-0.85, 0.75), "Y": (0.0, 2.7), "R": (0.0, -2.7)}
# the place of a label on its edge, and its side
SIDE = {"u": (0.5, "above left"), "v": (0.45, "left"), "vu": (0.36, "below"), "i": (0.5, "left"), "p": (0.62, "above"),
        "j": (0.55, "below"), "q": (0.5, "above right"), "k": (0.5, "right"), "r": (0.5, "below left"),
        "f": (0.5, "left"), "g": (0.5, "below right"), "i[1]q": (0.4, "above")}


@figure("a10-tria-octahedron", size=(0.9 * FULL, 3.3), alt=ALT)
def octahedron(c):
    for f in sorted(GOOD, key=lambda f: "Z" in f):                    # the faces at the back first
        c.region([AT[v] for v in sorted(f)], color="accent", k=0.8 if "Z" in f else 0.9)
    for e, name in EDGES.items():
        (x0, y0), (x1, y1) = AT[e[0]], AT[e[1]]
        n = ((x1 - x0) ** 2 + (y1 - y0) ** 2) ** 0.5
        s = 0.3 / n
        a, b = (x0 + s * (x1 - x0), y0 + s * (y1 - y0)), (x1 - s * (x1 - x0), y1 - s * (y1 - y0))
        back = "P" in e
        c.arrow(a, b, color="muted" if back else "ink", width=0.8 if back else 1.1)
        if e in SHIFT:
            c.equal_marks(a, b, n=1, color="muted" if back else "ink")
        t, side = SIDE[name]
        c.label((a[0] + t * (b[0] - a[0]), a[1] + t * (b[1] - a[1])), name, pos=side, size="small", gap=3.5,
                color="muted" if back else "ink")
    for v, p in AT.items():
        c.label(p, v, pos="center")
