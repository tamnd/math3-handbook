"""F10, Chapter 10, fig:clto-normal-form. A nested formula and its normal form, as trees.

The formula is ex y (R(x, y) and (S(y) or ex z T(y, z))). The program computes its normal form as a list of regular
formulas (a list of bound variables and a list of atoms each), with the rules of Lemma 10.3: meets distribute over
joins, and "there is" passes through joins and moves out of meets (the bound variables here are distinct, so no
renaming is needed). It builds the tree of the normal form, checks that it has one join and that the join is the
root, and checks the two disjuncts of Example 10.3. Arrows on the left tree mark the meet where the distributive law
acts and the "there is" that the Frobenius law moves.
"""

from mhb.figlib import FULL, figure

PHI = ("ex", "y", ("and", ("atom", "R(x, y)"), ("or", ("atom", "S(y)"), ("ex", "z", ("atom", "T(y, z)")))))


def nf(t):
    """The normal form: a list of (bound variables, atoms)."""
    kind = t[0]
    if kind == "atom":
        return [((), (t[1],))]
    if kind == "or":
        return nf(t[1]) + nf(t[2])
    if kind == "and":
        return [(v1 + v2, a1 + a2) for v1, a1 in nf(t[1]) for v2, a2 in nf(t[2])]
    if kind == "ex":
        return [((t[1],) + v, a) for v, a in nf(t[2])]
    raise ValueError(kind)


NF = nf(PHI)
assert NF == [(("y",), ("R(x, y)", "S(y)")), (("y", "z"), ("R(x, y)", "T(y, z)"))]


def regular_tree(v, a):
    t = ("and",) + tuple(("atom", x) for x in a) if len(a) > 1 else ("atom", a[0])
    for x in reversed(v):
        t = ("ex", x, t)
    return t


NFTREE = ("or",) + tuple(regular_tree(v, a) for v, a in NF)


def joins(t, depth=0):
    """The depths of the joins in a tree."""
    kids = children(t)
    return ([depth] if t[0] == "or" else []) + [d for k in kids for d in joins(k, depth + 1)]


def children(t):
    if t[0] == "atom":
        return []
    if t[0] == "ex":
        return [t[2]]
    return list(t[1:])


assert joins(NFTREE) == [0]                                           # one join, at the root
assert joins(PHI) == [2]                                              # the join of the formula is in the middle


def tex(t):
    return {"atom": lambda: t[1], "and": lambda: "\\wedge", "or": lambda: "\\vee",
            "ex": lambda: f"\\exists {t[1]}"}[t[0]]()


def layout(t, depth=0, nxt=None):
    """Places (x, -depth) of the nodes, with the leaves at 0, 1, 2, ... from the left; returns (place, edges)."""
    if nxt is None:
        nxt = [0]
    kids = children(t)
    if not kids:
        x = nxt[0]
        nxt[0] += 1
        return {"t": t, "p": (float(x), -depth), "kids": []}
    ks = [layout(k, depth + 1, nxt) for k in kids]
    x = sum(k["p"][0] for k in ks) / len(ks)
    return {"t": t, "p": (x, -depth), "kids": ks}


def walk(node):
    yield node
    for k in node["kids"]:
        yield from walk(k)


SX, SY = 1.25, 0.5


def draw(c, root, x0):
    for node in walk(root):
        p = (x0 + SX * node["p"][0], SY * node["p"][1])
        for k in node["kids"]:
            q = (x0 + SX * k["p"][0], SY * k["p"][1])
            c.segment((p[0], p[1] - 0.15), (q[0], q[1] + 0.16), color="muted", width=0.5)
        color = "accent" if node["t"][0] == "or" else "ink"
        c.label(p, tex(node["t"]), pos="center", size="footnotesize", color=color)


def find(root, pred):
    return next(n for n in walk(root) if pred(n["t"]))


ALT = ("Left: the tree of the formula. Its root is there is y, then and, with the leaf R of x y and a node or in the "
       "middle, whose children are S of y and there is z over T of y z. Marks point to the and node, distributive "
       "law, and to the there is z node, Frobenius law. Right: the normal form, an or at the root with two branches, "
       "there is y over R and S, and there is y, there is z over R and T.")


@figure("f10-clto-normal-form", size=(FULL * 0.9, 2.1), panels=2, share=False, ratios=(1.0, 1.1), alt=ALT)
def normal_form(left, right):
    L = layout(PHI)
    R = layout(NFTREE)
    assert max(-n["p"][1] for n in walk(L)) == 4 and max(-n["p"][1] for n in walk(R)) == 4
    left.view(-1.2, 3.6, -2.3, 0.3)
    right.view(-0.6, 4.4, -2.3, 0.3)
    draw(left, L, 0.0)
    draw(right, R, 0.0)
    a = find(L, lambda t: t[0] == "and")["p"]
    e = find(L, lambda t: t[0] == "ex" and t[1] == "z")["p"]
    pa, pe = (SX * a[0], SY * a[1]), (SX * e[0], SY * e[1])
    left.arrow((pa[0] - 0.9, pa[1] + 0.25), (pa[0] - 0.2, pa[1] + 0.03), color="accent", width=0.5)
    left.text((pa[0] - 0.9, pa[1] + 0.25), "distributive", pos="left", size="scriptsize", color="accent")
    left.arrow((pe[0] + 0.55, pe[1] + 0.3), (pe[0] + 0.25, pe[1] + 0.06), color="accent", width=0.5)
    left.text((pe[0] + 0.55, pe[1] + 0.3), "Frobenius", pos="above", size="scriptsize", color="accent")
