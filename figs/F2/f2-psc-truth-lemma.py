"""F2, Chapter 4, fig:psc-truth-lemma. The formation tree of (p and not q) -> (q or r), with the value of each node
under the assignment v of a maximal consistent set with p in it and q, r not in it. A node is marked when it lies in
the set, which by the truth lemma is when its value is 1.

The program computes the values from the leaves up and checks the root value 0.
"""

from mhb.figlib import WIDE, figure

V = {"p": 1, "q": 0, "r": 0}
# node: (tex, kind, children, position, part of prop:psc-maximal-properties)
NODES = {
    "root": (r"(p \wedge \neg q) \to (q \vee r)", "imp", ["and", "or"], (5.1, 4.6), "6"),
    "and": (r"p \wedge \neg q", "and", ["p", "nq"], (2.6, 3.3), "4"),
    "or": (r"q \vee r", "or", ["q2", "r"], (7.6, 3.3), "5"),
    "p": ("p", "var", [], (1.4, 2.0), None),
    "nq": (r"\neg q", "not", ["q1"], (3.8, 2.0), "3"),
    "q1": ("q", "var", [], (3.8, 0.7), None),
    "q2": ("q", "var", [], (6.8, 2.0), None),
    "r": ("r", "var", [], (8.4, 2.0), None),
}


def val(n):
    tex, kind, kids, _, _ = NODES[n]
    if kind == "var":
        return V[tex]
    a = [val(k) for k in kids]
    return {"imp": lambda: max(1 - a[0], a[1]), "and": lambda: min(a), "or": lambda: max(a),
            "not": lambda: 1 - a[0]}[kind]()


VAL = {n: val(n) for n in NODES}
assert VAL["root"] == 0 and VAL["and"] == 1 and VAL["nq"] == 1 and VAL["or"] == 0

ALT = ("A formation tree. The root is (p and not q) implies (q or r), with value 0, not marked, beside it part 6. Its "
       "children are p and not q, value 1, marked, part 4, and q or r, value 0, part 5. Under p and not q are the leaf "
       "p, value 1, marked, and not q, value 1, marked, part 3, with the leaf q, value 0, under it. Under q or r are "
       "the leaves q and r, both with value 0. Marked nodes are the ones in Gamma star.")


@figure("f2-psc-truth-lemma", size=(WIDE, 2.15), alt=ALT)
def truth(c):
    W, H = (WIDE - 0.12) * 2.54, (2.15 - 0.12) * 2.54
    c.view(0, W, 0, H)
    for n, (tex, kind, kids, (x, y), part) in NODES.items():
        for k in kids:
            kx, ky = NODES[k][3]
            c.segment((x, y - 0.3), (kx, ky + 0.3), color="muted", width=0.5)
    for n, (tex, kind, kids, (x, y), part) in NODES.items():
        inside = VAL[n] == 1
        col = "accent" if inside else "ink"
        w = 0.35 + 0.11 * len(tex.replace("\\", "").replace(" ", "")) * (0.55 if len(tex) > 3 else 1)
        if inside:
            c.rounded_rect(x - w, y - 0.27, x + w, y + 0.27, 0.12, color="accent", width=0.5)
        c.label((x, y), tex, pos="center", size="small", color=col)
        c.label((x + w + 0.08, y), str(VAL[n]), pos="right", size="small", color=col, gap=0)
        if part:
            c.text((x + w + 0.08, y - 0.4), "part " + part, pos="right", size="scriptsize", color="muted", gap=0)
    c.label((0.1, 0.7), r"p \in \Gamma^*, \ q, r \notin \Gamma^*", pos="right", size="small", gap=0)
