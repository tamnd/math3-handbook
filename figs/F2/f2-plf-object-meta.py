"""F2, Chapter 1, fig:plf-object-meta. The two layers: formulas of the object language below, statements of the metalanguage about them above.

The program checks that the double arrow of F1 stands only in the upper layer.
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


FORMULAS = [r"(p \to q)", r"\neg (p \wedge \neg p)", r"(p \vee \bot)"]
META = [r"(p \to q) \text{ is a formula}", r"\models \neg (p \wedge \neg p)",
        r"\Gamma \models \varphi \;\Rightarrow\; \Gamma \cup \{\neg \varphi\} \text{ is unsatisfiable}"]
# the symbol of implication between statements stands only in the upper layer
assert all(r"\Rightarrow" not in f for f in FORMULAS) and any(r"\Rightarrow" in m for m in META)
# each statement of the upper layer that names a formula points to it
POINTS = {0: 0, 1: 1}

ALT = ("Two horizontal bands, one above the other. The lower band, the object language, holds three formulas: (p implies "
       "q), not (p and not p), and (p or falsum). The upper band, the metalanguage, holds three statements about "
       "formulas: (p implies q) is a formula; not (p and not p) is a tautology; and if Gamma entails phi, then Gamma "
       "with not phi added is unsatisfiable, written with the double arrow. Arrows go down from the first two "
       "statements to the formulas that they are about.")


@figure("f2-plf-object-meta", size=(FULL, 1.9), alt=ALT)
def object_meta(c):
    W = 16.0
    c.rounded_rect(0, 0, W, 1.4, 0.15, color="accent", width=0.6, fill=tint("accent", 0.9))
    c.text((0.25, 0.3), "object language: the formulas that the book studies", pos="right", color="accent")
    c.rounded_rect(0, 2.3, W, 3.9, 0.15, color="ink", width=0.6, fill="white")
    c.text((0.25, 3.6), "metalanguage: statements about formulas, proved with the logic of F1", pos="right",
           color="accent")
    fx = [2.2, 7.4, 12.6]
    for x, f in zip(fx, FORMULAS):
        c.label((x, 0.9), f, pos="center")
    mx = [2.2, 6.4, 12.0]
    for x, m in zip(mx, META):
        c.label((x, 2.85), m, pos="center")
    for i, j in POINTS.items():
        c.arrow((mx[i], 2.55), (fx[j], 1.2), width=0.5, color="muted")
