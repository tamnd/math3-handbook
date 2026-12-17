"""C3, Chapter 8, fig:spm-etree. The elimination trees of the 3 by 3 grid in the natural order and in a nested
dissection order.

The program finds each tree by Liu's algorithm and checks it against the definition: the parent of column j is the
first row below the diagonal with a nonzero in column j of L, from the elimination on the graph. In the natural
order the tree is the path 1, 2, ..., 9 and L has 29 nonzeros; in the nested dissection order (the middle column
last, numbered 7, 8, 9 from the top) the tree has 5 levels and L has 26 nonzeros."""

from _spm import draw_graph, eliminate, etree, grid_graph, nested_dissection, permute, tree_layout
from mhb.figlib import WIDE, figure

K = 3
G = grid_graph(K)
ORDERS = {"natural": list(range(K * K)), "nd": nested_dissection(K)[0]}
DATA = {}
for name, order in ORDERS.items():
    pg = permute(G, order)
    par = etree(pg)
    ent = eliminate(pg)
    first = [min([i for (i, j) in ent if j == c and i > c], default=-1) for c in range(K * K)]
    assert par == first, name
    label = [0] * (K * K)
    for new, v in enumerate(order):
        label[v] = new
    DATA[name] = (pg, par, label, len(ent))
assert DATA["natural"][1] == [1, 2, 3, 4, 5, 6, 7, 8, -1] and DATA["natural"][3] == 29
assert [v + 1 for v in ORDERS["nd"]] == [1, 7, 4, 3, 9, 6, 2, 5, 8]
assert [p + 1 for p in DATA["nd"][1]] == [3, 3, 7, 6, 6, 7, 8, 9, 0] and DATA["nd"][3] == 26


def levels(par):
    """The number of levels of the tree: the most vertices on a way from a vertex up to its root."""
    lev = [0] * len(par)
    for j in reversed(range(len(par))):
        lev[j] = 1 if par[j] == -1 else lev[par[j]] + 1
    return max(lev)


assert levels(DATA["natural"][1]) == 9 and levels(DATA["nd"][1]) == 5

ALT = ("Two panels. Each shows the 3 by 3 grid with the new number of each point, and to its right the "
       "elimination tree with the root 9 at the top. In (a), the natural order, the tree is a single path from 9 "
       "down to 1. In (b), the nested dissection order numbers the middle column 7, 8, 9 and the tree branches: "
       "9, 8 and 7 form the trunk, and below 7 hang the two subtrees 3 with children 1, 2 and 6 with children 4, 5.")


def panel(c, name):
    pg, par, label, _ = DATA[name]
    gpos = {label[v]: (0.9 * (v % K), -0.9 * (v // K) - 0.4) for v in range(K * K)}
    draw_graph(c, pg, gpos)
    tpos = tree_layout(par, dx=0.75, dy=0.62)
    x0 = 3.0
    tp = {v: (x0 + p[0], p[1]) for v, p in tpos.items()}
    tree = {v: set() for v in range(K * K)}
    for j, p in enumerate(par):
        if p >= 0:
            tree[j].add(p)
            tree[p].add(j)
    draw_graph(c, tree, tp)


@figure("c3-spm-etree", size=(WIDE, 2.4), panels=2, alt=ALT)
def etree_fig(a, b):
    panel(a, "natural")
    a.caption = "natural order"
    panel(b, "nd")
    b.caption = "nested dissection order"
