"""F2, Chapter 2, fig:bool-tseitin. The Tseitin transformation of (p and q) or not r, drawn on its formation tree.

The program writes the 9 clauses and checks two facts by brute force: for each assignment to p, q and r there is exactly
one way to set x1, x2, x3 that satisfies the clauses other than the unit x1, and with it x1 has the value of the
formula. So the 9 clauses are satisfiable exactly when the formula is.
"""

import itertools

from mhb.figlib import WIDE, figure

# a literal is (name, sign); sign 1 is positive
N = lambda x: (x, 0)
P = lambda x: (x, 1)
NODE_CLAUSES = {
    "x1": [[N("x1"), P("x2"), P("x3")], [P("x1"), N("x2")], [P("x1"), N("x3")]],
    "x2": [[N("x2"), P("p")], [N("x2"), P("q")], [P("x2"), N("p"), N("q")]],
    "x3": [[N("x3"), N("r")], [P("x3"), P("r")]],
}
UNIT = [[P("x1")]]
ALL = [cl for cs in NODE_CLAUSES.values() for cl in cs] + UNIT
assert len(ALL) == 9


def sat(cs, v):
    return all(any(v[x] == s for x, s in cl) for cl in cs)


DEFS = [cl for cs in NODE_CLAUSES.values() for cl in cs]
for p, q, r in itertools.product((0, 1), repeat=3):
    phi = int((p and q) or not r)
    ext = [xs for xs in itertools.product((0, 1), repeat=3)
           if sat(DEFS, dict(p=p, q=q, r=r, x1=xs[0], x2=xs[1], x3=xs[2]))]
    assert len(ext) == 1 and ext[0][0] == phi
    assert any(sat(ALL, dict(p=p, q=q, r=r, x1=a, x2=b, x3=c)) for a, b, c in itertools.product((0, 1), repeat=3)) \
        == bool(phi)


def tex(cl):
    return r" \vee ".join((r"\neg " if s == 0 else "") + (x if x in "pqr" else f"x_{x[1]}") for x, s in cl)


ALT = ("The formation tree of p and q, or not r. The root, an or node, has the new variable x1, its left child, the "
       "and node of p and q, has x2, and its right child, the negation of r, has x3. Beside x1 are the clauses not x1 "
       "or x2 or x3, x1 or not x2, x1 or not x3. Beside x2 are not x2 or p, not x2 or q, x2 or not p or not q. Beside "
       "x3 are not x3 or not r, and x3 or r. Above the root is the unit clause x1. Nine clauses in all.")


@figure("f2-bool-tseitin", size=(WIDE, 2.3), alt=ALT)
def tseitin(c):
    pos = {"x1": (0.0, 0.0), "x2": (-1.6, -1.1), "x3": (1.6, -1.1), "p": (-2.3, -2.2), "q": (-0.9, -2.2),
           "r": (1.6, -2.2)}
    sym = {"x1": r"\vee", "x2": r"\wedge", "x3": r"\neg"}
    for a, b in (("x1", "x2"), ("x1", "x3"), ("x2", "p"), ("x2", "q"), ("x3", "r")):
        c.segment(pos[a], pos[b], color="muted", width=0.5)
    for k in ("x1", "x2", "x3"):
        c.circle(pos[k], 0.2, color="ink", width=0.5, fill="white")
        c.label(pos[k], sym[k], pos="center")
        x, y = pos[k]
        c.label((x - 0.22 if k != "x3" else x + 0.22, y + 0.15), f"x_{k[1]}", pos="above left" if k != "x3"
                else "above right", color="accent", size="footnotesize")
    for k in ("p", "q", "r"):
        c.circle(pos[k], 0.2, color="ink", width=0.5, fill="white")
        c.label(pos[k], k, pos="center")
    # the clauses beside each inner node
    side = {"x1": (0.6, 0.0, "right"), "x2": (-2.3, -1.1, "left"), "x3": (2.2, -1.1, "right")}
    for k, (x, y, where) in side.items():
        cs = NODE_CLAUSES[k]
        for n, cl in enumerate(cs):
            yy = y + (len(cs) - 1) * 0.16 - n * 0.32
            c.label((x, yy), tex(cl), pos=where, size="footnotesize")
    c.label((0.0, 0.55), r"\text{unit clause } x_1", pos="above", color="accent", size="footnotesize")
