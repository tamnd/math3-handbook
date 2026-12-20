"""F3, Chapter 5, fig:oar-cnf-tree. The normal form of omega^(omega+1)*2 + omega^3 + 5 as a tree.

A normal form is a list of terms (exponent, coefficient), and each exponent is again a normal form. The root stands for
the ordinal; it has one child for each term, and below a term hang the terms of its exponent. The program builds the
tree from the nested lists, puts the leaves at even steps from left to right and each other node above the middle of
its children, and checks that there are 7 term nodes and that the leaves are the terms with exponent 0.
"""

from mhb.figlib import FULL, figure

ZERO = []
ONE = [(ZERO, 1)]
OMEGA_PLUS_ONE = [(ONE, 1), (ZERO, 1)]
THREE = [(ZERO, 3)]
ALPHA = [(OMEGA_PLUS_ONE, 2), (THREE, 1), (ZERO, 5)]
POWER = {id(ONE): r"\omega", id(OMEGA_PLUS_ONE): r"\omega^{\omega + 1}", id(THREE): r"\omega^3"}


def name(term):
    exp, c = term
    if not exp:
        return str(c)
    return POWER[id(exp)] + ("" if c == 1 else rf" \cdot {c}")


NODES = []        # (x, depth, label, is_leaf)
EDGES = []
STEP = 1.5
_leaf = [0]


def place(term, depth):
    kids = [place(t, depth + 1) for t in term[0]]
    if kids:
        x = sum(NODES[k][0] for k in kids) / len(kids)
    else:
        x = STEP * _leaf[0]
        _leaf[0] += 1
    NODES.append((x, depth, name(term), not kids))
    i = len(NODES) - 1
    EDGES.extend((i, k) for k in kids)
    return i


TOPS = [place(t, 1) for t in ALPHA]
ROOT_X = sum(NODES[t][0] for t in TOPS) / len(TOPS)
assert len(NODES) == 7
assert sorted(n[2] for n in NODES if n[3]) == ["1", "1", "3", "5"]

ALT = ("A tree with the ordinal omega to the omega plus 1 times 2, plus omega cubed, plus 5 at the root. The root has "
       "three children, the terms omega to the omega plus 1 times 2, omega cubed, and 5. Below the first term hang "
       "omega and 1, the terms of omega plus 1, and below omega hangs 1. Below omega cubed hangs 3. The nodes 1, 1, 3 "
       "and 5 are leaves.")


def y(depth):
    return -0.75 * depth


@figure("f3-oar-cnf-tree", size=(FULL, 2.0), alt=ALT)
def cnf_tree(c):
    root = (ROOT_X, y(0))
    for t in TOPS:
        c.segment(root, (NODES[t][0], y(1)), color="muted")
    for i, k in EDGES:
        c.segment((NODES[i][0], y(NODES[i][1])), (NODES[k][0], y(NODES[k][1])), color="muted")
    c.point(root, r=2.0, color="accent")
    c.label(root, r"\omega^{\omega + 1} \cdot 2 + \omega^3 + 5", pos="above", color="accent")
    for k, (x, d, lab, leaf) in enumerate(NODES):
        c.point((x, y(d)), r=1.6, hollow=leaf)
        # a node with two children has an edge down to the right, so its label goes to the left
        fork = sum(1 for i, _ in EDGES if i == k) >= 2
        c.label((x, y(d)), lab, pos="below" if leaf else "left" if fork else "right", size="small")
