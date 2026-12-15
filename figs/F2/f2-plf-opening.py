"""F2, Chapter 1, fig:plf-opening. One formula drawn three ways: as a string of symbols, as its formation tree, and as its truth table.

The program computes the table from the tuple form of the formula by the recursion of Section 1.4, and checks that the string
has the ten symbols drawn and that the formula is false only in the row where p, q and r are all 1.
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


PHI = ("→", ("∧", "p", "q"), ("¬", "r"))
SYMBOLS = ["(", "(", "p", "∧", "q", ")", "→", "¬", "r", ")"]
assert "".join(SYMBOLS) == official(PHI).replace(" ", "")
ROWS = [dict(p=1 - (r >> 2 & 1), q=1 - (r >> 1 & 1), r=1 - (r & 1)) for r in range(8)]
VALUES = [value(PHI, v) for v in ROWS]
assert VALUES == [0, 1, 1, 1, 1, 1, 1, 1]   # false only when p, q and r are all true

ALT = ("Three pictures of the formula ((p and q) implies not r). On the left, the formula as a row of ten boxes, one "
       "symbol in each: two left parentheses, p, and, q, a right parenthesis, implies, not, r and a right parenthesis. "
       "In the middle, its formation tree: the implication at the root, with the conjunction of p and q below on the "
       "left and the negation of r below on the right. On the right, its truth table with eight rows; the last column "
       "is 0 in the first row, where p, q and r are all 1, and 1 in the other seven rows.")


@figure("f2-plf-opening", size=(FULL, 2.2), alt=ALT)
def opening(c):
    w = 0.55
    top = 1.2
    c.text((len(SYMBOLS) * w / 2, top), "a string of symbols", color="accent")
    for i, s in enumerate(SYMBOLS):
        x = i * w
        c.rounded_rect(x, -0.3, x + w, 0.3, 0.05, color="ink", width=0.5)
        c.label((x + w / 2, 0), TEX.get(s, s), pos="center")
    # the formation tree
    x0 = 7.0
    c.text((x0 + 1.0, top), "a formation tree", color="accent")
    nodes = layout(PHI, x0=x0, dx=1.0, dy=1.0)
    for u, (x, y), parent in nodes:
        if parent is not None:
            px, py = nodes[parent][1]
            c.segment((px, py - 0.22), (x, y + 0.22), width=0.5)
    for u, (x, y), parent in nodes:
        sym = u if isinstance(u, str) else u[0]
        c.circle((x, y), 0.22, color="ink", width=0.5, fill="white")
        c.label((x, y), TEX.get(sym, sym), pos="center")
    # the truth table
    x1, h, cw = 11.0, 0.42, 0.6
    c.text((x1 + 1.5 * cw, top), "a truth table", color="accent")
    for j, name in enumerate(["p", "q", "r", r"\varphi"]):
        c.label((x1 + j * cw, 0.55), name, pos="center", color="accent" if j == 3 else "ink")
    c.segment((x1 - 0.3, 0.33), (x1 + 3.3 * cw, 0.33), color="ink", width=0.5)
    c.segment((x1 + 2.5 * cw, 0.7), (x1 + 2.5 * cw, 0.3 - 8 * h), color="ink", width=0.5)
    for i, (v, val) in enumerate(zip(ROWS, VALUES)):
        y = 0.1 - i * h
        for j, name in enumerate("pqr"):
            c.label((x1 + j * cw, y), str(v[name]), pos="center")
        c.label((x1 + 3 * cw, y), str(val), pos="center", color="accent")
