"""D13, Chapter 10, fig:mdm-trees. The plane graph G with a = 12, b = 13, c = 23, d = 24, e = 34 and its dual G*.
Checked: each dashed edge x* crosses the solid edge x exactly once and meets no other solid edge and no other dashed
edge except at common ends; G and G* have eight spanning trees each; for each spanning tree T of G the partners of
the edges outside T form a spanning tree of G*; the thick edges are the tree a, c, e and its partner tree b*, d*."""

from itertools import combinations

from mhb.figlib import figure

V = {1: (0.0, 0.75), 2: (1.5, 1.5), 3: (1.5, 0.0), 4: (3.0, 0.75)}
EDGE = {"a": (1, 2), "b": (1, 3), "c": (2, 3), "d": (2, 4), "e": (3, 4)}
P, Q, O = (1.0, 0.75), (2.0, 0.75), (1.5, 2.4)
DUAL = {
    "a": [P, (0.7, 1.3), O],
    "b": [P, (0.8, 0.2), (-0.3, 0.3), (-0.3, 1.6), O],
    "c": [P, Q],
    "d": [Q, (2.3, 1.3), O],
    "e": [Q, (2.2, 0.2), (3.3, 0.3), (3.3, 1.6), O],
}
DEND = {"a": ("p", "o"), "b": ("p", "o"), "c": ("p", "q"), "d": ("q", "o"), "e": ("q", "o")}
TREE = {"a", "c", "e"}


def cross(p1, p2, q1, q2):
    def orient(a, b, c):
        v = (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])
        return (v > 1e-12) - (v < -1e-12)
    return (orient(p1, p2, q1) * orient(p1, p2, q2) < 0) and (orient(q1, q2, p1) * orient(q1, q2, p2) < 0)


def pieces(pts):
    return list(zip(pts, pts[1:]))


for x, pts in DUAL.items():
    for y, (u, v) in EDGE.items():
        n = sum(cross(s, t, V[u], V[v]) for s, t in pieces(pts))
        assert n == (1 if x == y else 0), (x, y, n)
    for y, qts in DUAL.items():
        if x < y:
            assert not any(cross(s, t, s2, t2) for s, t in pieces(pts) for s2, t2 in pieces(qts))


def tree(edges, ends, nv):
    parent = {}

    def find(v):
        while parent.get(v, v) != v:
            v = parent[v]
        return v
    for x in edges:
        ru, rv = find(ends[x][0]), find(ends[x][1])
        if ru == rv:
            return False
        parent[ru] = rv
    return len(edges) == nv - 1


T1 = [set(s) for s in combinations("abcde", 3) if tree(s, EDGE, 4)]
T2 = [set(s) for s in combinations("abcde", 2) if tree(s, DEND, 3)]
assert len(T1) == 8 and len(T2) == 8
assert all(set("abcde") - t in T2 for t in T1)
assert TREE in T1 and set("abcde") - TREE == {"b", "d"}

ALT = ("A plane graph with four dots: 1 at the left, 2 at the top, 3 at the bottom and 4 at the right, with the "
       "edges a from 1 to 2, b from 1 to 3, c from 2 to 3 upright in the middle, d from 2 to 4 and e from 3 to 4. "
       "The edges a, c and e are thick. Three rings mark the dual vertices: one inside each triangle and one above "
       "the graph for the outer face. Dashed edges join them, each crossing one solid edge. The dashed edges that "
       "cross b and d are thick.")


@figure("d13-mdm-trees", size=(3.0, 2.3), aspect="equal", alt=ALT)
def trees(ax):
    for x, (u, v) in EDGE.items():
        thick = x in TREE
        ax.segment(V[u], V[v], color="accent" if thick else "muted", width=1.8 if thick else 0.8)
    for x, pts in DUAL.items():
        thick = x not in TREE
        ax.path(pts, color="accent" if thick else "muted", width=1.4 if thick else 0.6, dash="dashed")
    lab = {"a": ((0.62, 1.06), "above left"), "b": ((0.55, 0.47), "above right"), "c": ((1.5, 1.05), "right"),
           "d": ((2.38, 1.06), "above right"), "e": ((2.45, 0.47), "above left")}
    for x, (p, pos) in lab.items():
        ax.label(p, x, pos=pos, gap=1.5)
    vpos = {1: "left", 2: "above", 3: "below", 4: "right"}
    for v, p in V.items():
        ax.point(p, label=str(v), pos=vpos[v], r=2.0)
    for p in (P, Q, O):
        ax.point(p, hollow=True, r=2.2)
