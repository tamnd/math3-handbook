"""F2, Chapter 1, fig:plf-polish. One formation tree read as an infix string and as a string in Polish notation.

The program numbers the nodes in the order of a walk that visits each node before its children, and checks that the
symbols in that order spell the Polish string.
"""

from mhb.figlib import FULL, figure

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


PHI = ("→", ("→", "p", "q"), ("∨", ("¬", "p"), "r"))


def polish(t):
    if isinstance(t, str):
        return t
    return t[0] + "".join(polish(u) for u in t[1:])


assert official(PHI) == "((p → q) → (¬p ∨ r))"
assert polish(PHI) == "→→pq∨¬pr"

ALT = ("The formation tree of ((p implies q) implies (not p or r)), with the implication at the root. Each node "
       "carries a small number, the order in which a walk that visits each node before its children reaches it: 1 at "
       "the root, 2 at the left implication, 3 and 4 at p and q, 5 at the disjunction, 6 at the negation, 7 at p and "
       "8 at r. To the right of the tree, the infix string with all parentheses, and the Polish string implies "
       "implies p q or not p r, which lists the node symbols in the order of the numbers.")


@figure("f2-plf-polish", size=(FULL, 2.0), alt=ALT)
def polish_fig(c):
    nodes = layout(PHI, x0=0.0, dx=1.3, dy=0.95)
    for u, (x, y), parent in nodes:
        if parent is not None:
            px, py = nodes[parent][1]
            c.segment((px, py - 0.22), (x, y + 0.22), width=0.5)
    for k, (u, (x, y), parent) in enumerate(nodes, start=1):
        sym = u if isinstance(u, str) else u[0]
        c.circle((x, y), 0.22, color="ink", width=0.5, fill="white")
        c.label((x, y), TEX.get(sym, sym), pos="center")
        c.label((x + 0.3, y + 0.25), str(k), pos="center", color="accent", size="footnotesize", math=False)
    order = "".join(u if isinstance(u, str) else u[0] for u, _, _ in nodes)
    assert order == polish(PHI)   # the walk that visits a node before its children reads the Polish string
    x = 6.0
    c.text((x, -0.6), "infix:", pos="right", color="accent")
    c.label((x + 1.5, -0.6), tex(PHI, outer=True), pos="right")
    c.text((x, -1.6), "Polish:", pos="right", color="accent")
    c.label((x + 1.5, -1.6), r"\;".join(TEX.get(s, s) for s in polish(PHI)), pos="right")
