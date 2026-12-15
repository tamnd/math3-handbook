"""F2, Chapter 1, fig:plf-replacement. A subtree replaced by an equivalent subtree.

The program checks on all eight assignments that ¬(p ∧ q) and (¬p ∨ ¬q) have the same value, and that the two whole
formulas do too, as the replacement proposition says.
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


PHI = ("→", ("¬", ("∧", "p", "q")), "r")
PSI, PSI2 = ("¬", ("∧", "p", "q")), ("∨", ("¬", "p"), ("¬", "q"))
PHI2 = ("→", PSI2, "r")
ALLV = [dict(p=a, q=b, r=d) for a in (0, 1) for b in (0, 1) for d in (0, 1)]
assert all(value(PSI, v) == value(PSI2, v) for v in ALLV)     # ψ ≡ ψ′, by De Morgan
assert all(value(PHI, v) == value(PHI2, v) for v in ALLV)     # so φ ≡ φ′

ALT = ("Two formation trees side by side, joined by an arrow. The left tree is (not (p and q) implies r); its left "
       "subtree, not (p and q), is shaded. The right tree is ((not p or not q) implies r); its left subtree, (not p "
       "or not q), is shaded. The rest of the two trees, the root and the leaf r, is the same.")


def tree(c, t, x0, shade):
    nodes = layout(t, x0=x0, dx=1.0, dy=0.9)

    def under(i):
        while i is not None:
            if nodes[i][0] == shade:
                return True
            i = nodes[i][2]
        return False

    xs = [nodes[i][1][0] for i in range(len(nodes)) if under(i)]
    ys = [nodes[i][1][1] for i in range(len(nodes)) if under(i)]
    c.rounded_rect(min(xs) - 0.4, min(ys) - 0.4, max(xs) + 0.4, max(ys) + 0.4, 0.2, color="accent", width=0.5,
                   fill=tint("accent", 0.85))
    for u, (x, y), parent in nodes:
        if parent is not None:
            px, py = nodes[parent][1]
            c.segment((px, py - 0.22), (x, y + 0.22), width=0.5)
    for u, (x, y), parent in nodes:
        sym = u if isinstance(u, str) else u[0]
        c.circle((x, y), 0.22, color="ink", width=0.5, fill="white")
        c.label((x, y), TEX.get(sym, sym), pos="center")
    return nodes


@figure("f2-plf-replacement", size=(FULL, 1.9), alt=ALT)
def replacement(c):
    a = tree(c, PHI, 0.0, PSI)
    b = tree(c, PHI2, 7.0, PSI2)
    c.arrow((3.6, -0.9), (6.4, -0.9), width=0.6, color="accent")
    c.label((5.0, -0.55), r"\psi \equiv \psi'", pos="center", color="accent")
    c.label((a[0][1][0], 0.6), r"\varphi = " + tex(PHI), pos="center")
    c.label((b[0][1][0], 0.6), r"\varphi' = " + tex(PHI2), pos="center")
