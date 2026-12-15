"""F2, Chapter 1, fig:plf-consequence-sets. The assignments that satisfy Γ = {p → q, q → r} inside those that satisfy φ = p → r.

The program lists the eight assignments to p, q and r, finds the four that satisfy Γ and the six that satisfy φ, and
checks that the first set lies inside the second, which is Γ ⊨ φ.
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


GAMMA = [("→", "p", "q"), ("→", "q", "r")]
PHI = ("→", "p", "r")
ALLV = [dict(p=a, q=b, r=d) for a in (0, 1) for b in (0, 1) for d in (0, 1)]
SAT_G = [v for v in ALLV if all(value(g, v) for g in GAMMA)]
SAT_P = [v for v in ALLV if value(PHI, v)]
assert len(SAT_G) == 4 and len(SAT_P) == 6 and all(v in SAT_P for v in SAT_G)   # so Γ ⊨ φ


def name(v):
    return f"{v['p']}{v['q']}{v['r']}"


# the order on the line: the assignments that satisfy Γ, then the other ones that satisfy φ, then the rest
ORDER = SAT_G + [v for v in SAT_P if v not in SAT_G] + [v for v in ALLV if v not in SAT_P]
assert [name(v) for v in ORDER] == ["000", "001", "011", "111", "010", "101", "100", "110"]

ALT = ("Eight small labels in a row, the eight assignments to p, q and r written as strings of three digits: 000, 001, "
       "011, 111, 010, 101, 100 and 110. A dark region holds the first four, the assignments that satisfy both p "
       "implies q and q implies r. A larger light region holds the first six, the assignments that satisfy p implies "
       "r. A frame holds all eight. The first region lies inside the second, so the set Gamma entails phi.")


@figure("f2-plf-consequence-sets", size=(FULL, 1.5), alt=ALT)
def consequence_sets(c):
    w = 1.9
    c.rounded_rect(-0.9, -0.9, 8 * w - 0.6, 1.15, 0.2, color="ink", width=0.5, fill="white")
    c.rounded_rect(-0.7, -0.6, 6 * w - 0.9, 0.85, 0.2, color="accent", width=0.6, fill=tint("accent", 0.9))
    c.rounded_rect(-0.5, -0.4, 4 * w - 0.95, 0.4, 0.15, color="accent", width=0.8, fill=tint("accent", 0.7))
    for i, v in enumerate(ORDER):
        c.label((i * w + 0.05, 0), name(v), pos="center", math=False)
    c.label((1.5 * w, 0.62), r"v \text{ satisfies } \Gamma", pos="center", color="accent")
    c.label((5 * w - 0.2, 0.62), r"v \text{ satisfies } \varphi", pos="center", color="accent")
    c.text((7 * w - 0.3, 0.9), "all eight", pos="center", color="muted")
