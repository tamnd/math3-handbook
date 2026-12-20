"""F7, Chapter 8, fig:indt-w-tree. Two W-trees: the number 2, and a binary tree.

A W-tree is sup a f: a label a and a subtree f b for each b : B a. The program builds the tree of 2 by the map to of
prop:indt-nat-w (labels zero and succ, with no branch at zero and one branch, indexed by (), at succ), and the binary
tree node leaf 5 (node leaf 6 leaf) by WTree.node of the text (labels in Option Nat, two branches false and true
at some a, none at none). It checks the number of nodes and leaves, and draws each tree with its labels at the nodes
and the index of each branch on its edge.
"""

from f7indt import layout

from mhb.figlib import FULL, figure

BRANCHES = {"zero": [], "succ": ["()"], "none": [], "some": ["false", "true"]}


def sup(a, f):
    kind = a.split(" ")[0]
    return (a, [(b, f(b)) for b in BRANCHES[kind]])


def to(n):
    return sup("zero", None) if n == 0 else sup("succ", lambda _: to(n - 1))


LEAF = sup("none", None)


def node(l, a, r):
    return sup(f"some {a}", lambda b: r if b == "true" else l)


def size(t):
    return 1 + sum(size(s) for _, s in t[1])


TWO = to(2)
TREE = node(LEAF, 5, node(LEAF, 6, LEAF))
assert size(TWO) == 3 and size(TREE) == 5
assert [b for b, _ in TREE[1]] == ["false", "true"] and TREE[1][0][1] == LEAF


def plain(t):
    """The tree for layout(): node labels, with the branch index kept in a side list."""
    return (t[0], [plain(s) for _, s in t[1]])


def edges(t, out):
    for b, s in t[1]:
        out.append(b)
        edges(s, out)
    return out


def tex(a):
    if a.startswith("some "):
        return r"\mathrm{some}\," + a[5:]
    return r"\mathrm{" + a + "}"


H = 1.7
ALT = ("Two trees. Left, the number 2: a node succ, an edge marked () down to another node succ, an edge marked () "
       "down to a leaf zero. Right, a binary tree: the root some 5 with an edge false to the leaf none and an edge "
       "true to the node some 6, which has an edge false and an edge true to two leaves none.")


def draw(c, t, x0, y0, dx, dy):
    nodes = layout(plain(t), dx=dx, dy=dy)
    labs = edges(t, [])
    for k, (lab, (x, y), par) in enumerate(nodes):
        p = (x0 + x, y0 + y)
        leaf = not BRANCHES[lab.split(" ")[0]]
        if par is not None:
            q = (x0 + nodes[par][1][0], y0 + nodes[par][1][1])
            c.segment((q[0], q[1] - 0.09), (p[0], p[1] + 0.09), color="muted", width=0.5)
            m = ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)
            side = "left" if p[0] < q[0] - 0.01 else "right"
            b = labs[k - 1]
            c.label(m, r"\mathrm{" + b + "}" if b != "()" else "()", pos=side, size="scriptsize", color="series2")
        c.label(p, tex(lab), pos="center", size="footnotesize", color="series1" if leaf else "ink")


@figure("f7-indt-w-tree", size=(FULL, H), alt=ALT)
def w_tree(c):
    c.view(0, FULL, 0, H)
    draw(c, TWO, 0.9, H - 0.18, 0.5, 0.5)
    draw(c, TREE, 2.75, H - 0.18, 0.55, 0.5)
    c.text((0.9, 0.05), "the number 2", pos="above", size="scriptsize", color="muted")
    c.text((3.75, 0.05), "node leaf 5 (node leaf 6 leaf)", pos="above", size="scriptsize", color="muted")
