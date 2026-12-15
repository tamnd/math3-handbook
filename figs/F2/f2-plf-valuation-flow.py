"""F2, Chapter 1, fig:plf-valuation-flow. Truth values move up the formation tree, from the leaves to the root.

The program computes the value at each node by the clauses of the extension theorem and checks the value 0 at the root.
"""

from mhb.figlib import HALF, figure, tint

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


PHI = ("→", ("∧", "p", "q"), ("¬", "r"))
V = {"p": 1, "q": 1, "r": 1}
NODES = layout(PHI, x0=0.0, dx=1.6, dy=1.1)
VALS = [value(u, V) for u, _, _ in NODES]
assert value(PHI, V) == 0 and VALS == [0, 1, 1, 1, 0, 1]

ALT = ("The formation tree of ((p and q) implies not r) under the assignment that gives p, q and r the value 1. "
       "Beside each node is a small box with its value: 1 at the leaves p, q and r, 1 at the conjunction, 0 at the "
       "negation of r, and 0 at the root. Arrows point up the edges, from the children to their parents, to show "
       "that each value is computed from the values below it.")


@figure("f2-plf-valuation-flow", size=(HALF, 2.0), alt=ALT)
def valuation_flow(c):
    for u, (x, y), parent in NODES:
        if parent is not None:
            px, py = NODES[parent][1]
            c.arrow((x, y + 0.24), (px, py - 0.24), width=0.6, color="accent")
    for (u, (x, y), parent), val in zip(NODES, VALS):
        sym = u if isinstance(u, str) else u[0]
        c.circle((x, y), 0.24, color="ink", width=0.5, fill="white")
        c.label((x, y), TEX.get(sym, sym), pos="center")
        c.rounded_rect(x + 0.34, y - 0.2, x + 0.74, y + 0.2, 0.05, color="accent", width=0.5,
                       fill=tint("accent", 0.85))
        c.label((x + 0.54, y), str(val), pos="center")
