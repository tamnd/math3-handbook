"""F2, Chapter 1, fig:plf-subformulas. The subformulas of a formula as the labels of the nodes of its formation tree.

The program computes Sub by the recursion of Section 1.3 and checks that it is the set of node labels: 8 subformulas on
10 nodes.
"""

from mhb.figlib import FULL, figure, tint

TEX = {"¬": r"\neg", "∧": r"\wedge", "∨": r"\vee", "→": r"\to", "↔": r"\leftrightarrow", "⊥": r"\bot"}


def official(t):
    """The official string of a formula given as a nested tuple: a variable, ("¬", a) or (c, a, b)."""
    if isinstance(t, str):
        return t
    if t[0] == "¬":
        return "¬" + official(t[1])
    return "(" + official(t[1]) + " " + t[0] + " " + official(t[2]) + ")"


def tex(t, outer=False):
    """The formula in LaTeX, with the outer parentheses left out unless outer is true."""
    def go(u):
        if isinstance(u, str):
            return TEX.get(u, u)
        if u[0] == "¬":
            return r"\neg " + go(u[1])
        return "(" + go(u[1]) + " " + TEX[u[0]] + " " + go(u[2]) + ")"
    s = go(t)
    return s[1:-1] if not outer and not isinstance(t, str) and t[0] != "¬" else s


def value(t, v):
    """The value of the formula under the assignment v, by recursion on the tuple."""
    if isinstance(t, str):
        return 0 if t == "⊥" else v[t]
    if t[0] == "¬":
        return 1 - value(t[1], v)
    a, b = value(t[1], v), value(t[2], v)
    return {"∧": min(a, b), "∨": max(a, b), "→": max(1 - a, b), "↔": int(a == b)}[t[0]]


def layout(t, x0=0.0, dx=1.0, dy=1.0):
    """The nodes of the formation tree as (subtree, (x, y), parent index), the leaves dx apart from left to right and
    each level dy below the one above; a node with two children sits midway between them."""
    nodes = []
    nxt = [x0]

    def go(u, depth, parent):
        i = len(nodes)
        nodes.append([u, None, parent])
        if isinstance(u, str):
            x = nxt[0]
            nxt[0] += dx
        else:
            xs = [nodes[go(c, depth + 1, i)][1][0] for c in u[1:]]
            x = sum(xs) / len(xs)
        nodes[i][1] = (x, -depth * dy)
        return i

    go(t, 0, None)
    return nodes


PHI = ("↔", ("¬", ("∧", "p", "q")), ("∨", ("¬", "p"), ("¬", "q")))


def subformulas(t):
    """Sub(φ) by the recursion of the text."""
    if isinstance(t, str):
        return {t}
    return {t}.union(*(subformulas(u) for u in t[1:]))


NODES = layout(PHI, x0=0.0, dx=2.2, dy=0.95)
assert len(NODES) == 10 and len(subformulas(PHI)) == 8   # p and q label two nodes each
# the subformulas are exactly the labels of the nodes
assert subformulas(PHI) == {u for u, _, _ in NODES}
SHADE = ("¬", ("∧", "p", "q"))

ALT = ("The formation tree of (not (p and q) if and only if (not p or not q)), with each node labelled by its whole "
       "subformula: the root by the whole formula, then not (p and q) and (not p or not q), then (p and q), not p and "
       "not q, and the leaves p, q, p and q. The subtree under not (p and q) is shaded. The tree has ten nodes, and the "
       "formula has eight subformulas, since p and q each label two leaves.")


def inside(i, root):
    while i is not None:
        if i == root:
            return True
        i = NODES[i][2]
    return False


@figure("f2-plf-subformulas", size=(FULL, 2.0), alt=ALT)
def subformula_tree(c):
    root = next(i for i, (u, _, _) in enumerate(NODES) if u == SHADE)
    xs = [NODES[i][1][0] for i in range(len(NODES)) if inside(i, root)]
    ys = [NODES[i][1][1] for i in range(len(NODES)) if inside(i, root)]
    c.rounded_rect(min(xs) - 0.7, min(ys) - 0.35, max(xs) + 0.7, max(ys) + 0.35, 0.2, color="accent", width=0.5,
                   fill=tint("accent", 0.88))
    for u, (x, y), parent in NODES:
        if parent is not None:
            px, py = NODES[parent][1]
            c.segment((px, py - 0.2), (x, y + 0.2), width=0.5, color="muted")
    for u, (x, y), parent in NODES:
        c.label((x, y), tex(u, outer=True), pos="center", halo=True)
