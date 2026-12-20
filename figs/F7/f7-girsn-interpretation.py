"""F7, Chapter 6, fig:girsn-interpretation. The type Nat as a tree, with the candidate of each node.

The tree of Nat = ∀X.(X → X) → X → X has a ∀ at the root, arrows inside and X at the leaves. Beside each node stands
the candidate that def:girsn-interpretation gives it: under ρ[X ↦ R] each leaf X gives R, each arrow gives the arrow
of the candidates of its children, and the root gives the intersection over all candidates R. The program builds the
tree from the type and computes each label by the clauses of the definition.
"""

from mhb.figlib import FULL, figure

NAT = ("all", "X", ("to", ("to", ("var", "X"), ("var", "X")), ("to", ("var", "X"), ("var", "X"))))


def cand(t, env):
    """The candidate of the type t as TeX, with env mapping each type variable to its candidate."""
    if t[0] == "var":
        return env[t[1]]
    if t[0] == "to":
        a, b = cand(t[1], env), cand(t[2], env)
        return (f"({a})" if t[1][0] == "to" else a) + r" \to " + b
    return r"\textstyle\bigcap_{R \in \mathcal{C}} " + cand(t[2], {**env, t[1]: "R"})


def symbol(t):
    return {"var": t[1] if t[0] == "var" else "", "to": r"\to", "all": r"\forall X"}[t[0]]


def layout(t, x0, x1, y, dy, out):
    """Place the nodes: each node in the middle of its interval, the children splitting it."""
    xm = (x0 + x1) / 2
    out.append((t, (xm, y)))
    kids = [t[2]] if t[0] == "all" else ([t[1], t[2]] if t[0] == "to" else [])
    for k, kid in enumerate(kids):
        w = (x1 - x0) / len(kids)
        out.append(("edge", (xm, y), (x0 + k * w + w / 2, y - dy)))
        layout(kid, x0 + k * w, x0 + (k + 1) * w, y - dy, dy, out)
    return out


INNER = NAT[2]
assert cand(NAT, {}) == r"\textstyle\bigcap_{R \in \mathcal{C}} (R \to R) \to R \to R"
assert cand(INNER, {"X": "R"}) == r"(R \to R) \to R \to R"
H = 1.95
ALT = ("A tree for the type Nat. The root, for all X, carries the intersection over all candidates R of (R to R) to "
       "R to R. Its child, an arrow, carries (R to R) to R to R. The two arrows below carry R to R, and the four "
       "leaves X carry R.")


@figure("f7-girsn-interpretation", size=(FULL, H), alt=ALT)
def interpretation(c):
    c.view(0, FULL, 0, H)
    items = layout(NAT, 0.2, FULL - 1.6, H - 0.2, 0.47, [])
    for it in items:
        if it[0] == "edge":
            c.segment((it[1][0], it[1][1] - 0.09), (it[2][0], it[2][1] + 0.09), color="muted", width=0.5)
    env = {}
    for it in items:
        if it[0] == "edge":
            continue
        t, p = it
        c.label(p, symbol(t), pos="center", size="footnotesize")
        if t[0] == "all":
            env = {t[1]: "R"}
            text = cand(t, {})
        else:
            text = cand(t, env)
        if t[0] == "var":
            c.label((p[0], p[1] - 0.2), text, pos="center", size="scriptsize", color="series1")
        else:
            c.label((p[0] + 0.18, p[1]), text, pos="right", size="scriptsize", color="series1", gap=0)
