"""F6, Chapter 11, fig:kan-comma. The comma categories (K ↓ d) for a functor K from the poset x ≤ z ≥ y to the chain 0 < 1 < 2.

(a) The functor K with K(x) = 0, K(y) = 1 and K(z) = 2. (b) The comma categories (K ↓ 0), (K ↓ 1) and (K ↓ 2), with
their objects in ink. They have 1, 2 and 3 objects and 1, 2 and 5 morphisms. The category (K ↓ 1) is discrete, and
(K ↓ 2) has the terminal object z, so (Lan_K F)(1) = F(x) ⊔ F(y) and (Lan_K F)(2) = F(z) for each F. The program takes
the F with F(x) = {0} and F(y) = F(z) = {0, 1}, where F(x ≤ z) sends 0 to 0 and F(y ≤ z) is the identity. It computes
Lan_K F and Ran_K F and finds the sizes 1, 3, 2 and 1, 2, 2.
"""

from itertools import product

from mhb.figlib import FULL, figure

from _f6 import Diagram

C = ("x", "y", "z")
LEQ_C = sorted({(c, c) for c in C} | {("x", "z"), ("y", "z")})
D = (0, 1, 2)
LEQ_D = [(d, e) for d in D for e in D if d <= e]
K = {"x": 0, "y": 1, "z": 2}
assert all((K[c], K[c2]) in LEQ_D for c, c2 in LEQ_C)         # K is monotone, so it is a functor


def comma(d, over):
    """The objects and the morphisms of K ↓ d (over=True) or d ↓ K (over=False)."""
    objs = [c for c in C if ((K[c], d) if over else (d, K[c])) in LEQ_D]
    return objs, [(c, c2) for c, c2 in LEQ_C if c in objs and c2 in objs]


sizes = [(len(o), len(m)) for o, m in (comma(d, True) for d in D)]
assert sizes == [(1, 1), (2, 2), (3, 5)]
assert comma(1, True)[1] == [(c, c) for c in comma(1, True)[0]]   # K ↓ 1 is discrete
assert all(("z" == c2) for c, c2 in comma(2, True)[1] if c2 != c) and all((c, "z") in LEQ_C for c in C)
assert [(len(o), len(m)) for o, m in (comma(d, False) for d in D)] == [(3, 5), (2, 3), (1, 1)]

# F as sizes and maps on the pairs c ≤ c': F(x) = {0}, F(y) = F(z) = {0, 1}, x ↦ 0, y ↦ the identity
F = {"size": {"x": 1, "y": 2, "z": 2}, "map": {("x", "z"): (0,), ("y", "z"): (0, 1)}}
for c in C:
    F["map"][(c, c)] = tuple(range(F["size"][c]))


def lan():
    """Lan_K F by the colimit over K ↓ d: the pairs (c, i) with i in F(c), up to (c, i) ~ (c', F(c ≤ c')(i))."""
    cls = {}
    for d in D:
        objs, mors = comma(d, True)
        parent = {(c, i): (c, i) for c in objs for i in range(F["size"][c])}

        def find(p):
            while parent[p] != p:
                p = parent[p]
            return p
        for c, c2 in mors:
            for i in range(F["size"][c]):
                parent[find((c, i))] = find((c2, F["map"][(c, c2)][i]))
        roots = sorted({find(p) for p in parent})
        cls[d] = {p: roots.index(find(p)) for p in parent}
    size = {d: len(set(cls[d].values())) for d in D}
    maps = {(d, e): tuple(next(cls[e][p] for p in cls[d] if cls[d][p] == k) for k in range(size[d]))
            for d, e in LEQ_D}
    eta = {c: tuple(cls[K[c]][(c, i)] for i in range(F["size"][c])) for c in C}
    return {"size": size, "map": maps}, eta


def ran():
    """Ran_K F by the limit over d ↓ K: the compatible families, one element of F(c) for each c with d ≤ K(c)."""
    fams = {}
    for d in D:
        objs, mors = comma(d, False)
        fams[d] = [dict(zip(objs, v)) for v in product(*(range(F["size"][c]) for c in objs))
                   if all(F["map"][(c, c2)][dict(zip(objs, v))[c]] == dict(zip(objs, v))[c2] for c, c2 in mors)]
    size = {d: len(fams[d]) for d in D}
    maps = {(d, e): tuple(fams[e].index({c: f[c] for c in fams[e][0]} if fams[e] else {}) for f in fams[d])
            for d, e in LEQ_D}
    eps = {c: tuple(f[c] for f in fams[K[c]]) for c in C}
    return {"size": size, "map": maps}, eps


def nats(P, LEQ, A, B):
    """The transformations A ⇒ B between two functors from the poset P to finite sets, by brute force."""
    out = []
    for fam in product(*(list(product(range(B["size"][p]), repeat=A["size"][p])) for p in P)):
        b = dict(zip(P, fam))
        if all(B["map"][(p, q)][b[p][i]] == b[q][A["map"][(p, q)][i]] for p, q in LEQ for i in range(A["size"][p])):
            out.append(b)
    return out


def restrict(S):
    """The functor S K on C."""
    return {"size": {c: S["size"][K[c]] for c in C}, "map": {(c, c2): S["map"][(K[c], K[c2])] for c, c2 in LEQ_C}}


L, eta = lan()
R, eps = ran()
assert [L["size"][d] for d in D] == [1, 3, 2] and [R["size"][d] for d in D] == [1, 2, 2]
assert L["size"][1] == F["size"]["x"] + F["size"]["y"] and L["size"][2] == F["size"]["z"]
assert R["size"][0] == sum(1 for i in range(1) for j in range(2) if F["map"][("x", "z")][i] == F["map"][("y", "z")][j])
for d, e in LEQ_D:                                             # L and R are functors
    for f in (L, R):
        for e2 in D:
            if (e, e2) in LEQ_D:
                assert all(f["map"][(d, e2)][i] == f["map"][(e, e2)][f["map"][(d, e)][i]]
                           for i in range(f["size"][d]))
S_all = []
for a, b, c in product(range(3), repeat=3):
    for f01, f12 in product(product(range(b), repeat=a), product(range(c), repeat=b)):
        m = {(0, 1): f01, (1, 2): f12, (0, 2): tuple(f12[f01[i]] for i in range(a))}
        m.update({(d, d): tuple(range(n)) for d, n in zip(D, (a, b, c))})
        S_all.append({"size": dict(zip(D, (a, b, c))), "map": m})
assert len(S_all) == 47
for S in S_all:
    left = [tuple(tuple(beta[K[c]][eta[c][i]] for i in range(F["size"][c])) for c in C)
            for beta in nats(D, LEQ_D, L, S)]
    assert len(set(left)) == len(left) == len(nats(C, LEQ_C, F, restrict(S)))
    right = [tuple(tuple(eps[c][beta[K[c]][i]] for i in range(S["size"][K[c]])) for c in C)
             for beta in nats(D, LEQ_D, S, R)]
    assert len(set(right)) == len(right) == len(nats(C, LEQ_C, restrict(S), F))

ALT = ("Left: the poset with x and y at the bottom and z above both, and the chain 0, 1, 2 up at the right. Dashed "
       "accent arrows send x to 0, y to 1 and z to 2. Right: three copies of the poset x, y, z, labelled K over 0, "
       "K over 1 and K over 2. In the first only x is in ink, in the second x and y are in ink, and in the third all "
       "three and both lines are in ink.")

AT = {"x": (0.0, 0.0), "y": (0.8, 0.0), "z": (0.4, 1.2)}


def poset(c, shift, ink, labels=True):
    for p, q in (("x", "z"), ("y", "z")):
        col = "ink" if p in ink and q in ink else "muted"
        c.segment((AT[p][0] + shift, AT[p][1] + 0.18), (AT[q][0] + shift, AT[q][1] - 0.18), color=col)
    for n, (x, y) in AT.items() if labels else ():
        c.label((x + shift, y), n, pos="center", size="small", color="ink" if n in ink else "muted")


@figure("f6-kan-comma", size=(FULL, 2.0), panels=2, alt=ALT)
def comma_fig(a, b):
    poset(a, 0.0, C, labels=False)
    d = Diagram(a, size="small")
    for n, (x, y) in AT.items():
        d.obj(n, (x, y), n)
    for k in D:
        d.obj(str(k), (2.0, 0.6 * k), str(k))
    for k in (0, 1):
        a.segment((2.0, 0.6 * k + 0.18), (2.0, 0.6 * k + 0.42), color="ink")
    d.arr("x", "0", bend=-0.1, color="accent", dash="dashed")
    d.arr("y", "1", color="accent", dash="dashed")
    d.arr("z", "2", color="accent", dash="dashed")
    a.caption = r"$K \colon \mathcal{C} \to \mathcal{D}$"
    for k in D:
        objs = comma(k, True)[0]
        poset(b, 1.3 * k, objs)
        b.label((1.3 * k + 0.4, -0.45), rf"(K \downarrow {k})", pos="center", size="scriptsize")
    b.caption = r"$(K \downarrow d)$ for $d = 0, 1, 2$"
