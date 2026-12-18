"""F6, Chapter 4, fig:yon-naturality. The bijection θ of the Yoneda lemma is natural in X and in F.

Left: for h: X' → X, the composite with Hom(−, h) on the left and F(h) on the right. Right: for β: F ⇒ G, the
composite with β on the left and β_X on the right. The program takes random graphs as presheaves on the parallel
pair u, v: 0 → 1. It checks the left square for h = u and h = v, θ(α ∘ Hom(−, h)) = F(h)(θ(α)), for each α. It checks
the right square, θ(β ∘ α) = β_1(θ(α)), for 10 morphisms of graphs β found by a search.
"""

import random
from itertools import product

from mhb.figlib import FULL, figure

from _f6 import Diagram

HOM = {(0, 0): ["1_0"], (1, 1): ["1_1"], (0, 1): ["u", "v"], (1, 0): []}


def comp(h, f):
    return f if h.startswith("1_") else h


def act(F, f, e):
    V, E, src, tgt = F
    return e if f.startswith("1_") else (src if f == "u" else tgt)[e]


def size(F, x):
    return F[0] if x == 0 else F[1]


def nats(F, X):
    dom = [(y, h) for y in (0, 1) for h in HOM[(y, X)]]
    out = []
    for vals in product(*[range(size(F, y)) for y, _ in dom]):
        a = {h: v for (y, h), v in zip(dom, vals)}
        if all(a[comp(h, f)] == act(F, f, a[h]) for f in ("u", "v") for h in HOM[(1, X)]):
            out.append(a)
    return out


def graph_maps(F, G):
    """The morphisms of graphs F → G, as pairs (vertex map, edge map)."""
    out = []
    for pv in product(range(G[0]), repeat=F[0]):
        for pe in product(range(G[1]), repeat=F[1]):
            if all(G[2][pe[e]] == pv[F[2][e]] and G[3][pe[e]] == pv[F[3][e]] for e in range(F[1])):
                out.append((pv, pe))
    return out


def random_graph(r):
    nv = r.randrange(1, 4)
    ne = r.randrange(4)
    return (nv, ne, [r.randrange(nv) for _ in range(ne)], [r.randrange(nv) for _ in range(ne)])


r = random.Random(5)
betas = 0
for _ in range(100):
    F, G = random_graph(r), random_graph(r)
    for a in nats(F, 1):
        for h in ("u", "v"):           # α ∘ Hom(−, h) sends 1_0 to α_0(h ∘ 1_0) = α_0(h)
            assert a[h] == act(F, h, a["1_1"])
    for pv, pe in graph_maps(F, G)[:1]:
        if betas == 10:
            break
        for a in nats(F, 1):
            ba = {k: (pv if k in ("u", "v", "1_0") else pe)[v] for k, v in a.items()}
            assert ba in nats(G, 1) and ba["1_1"] == pe[a["1_1"]]
        betas += 1
assert betas == 10

ALT = ("Two squares. Left: Nat of Hom(minus, X) and F maps by theta to F(X) at the top; Nat of Hom(minus, X prime) "
       "and F maps by theta to F(X prime) at the bottom; down arrows compose with Hom(minus, h) and apply F(h). Right: "
       "the same with F and G, and down arrows compose with beta and apply beta X.")


@figure("f6-yon-naturality", size=(FULL, 1.9), panels=2, alt=ALT)
def naturality(a, b):
    d = Diagram(a, size="footnotesize")
    d.obj("N", (0.0, 1.3), r"\operatorname{Nat}(\operatorname{Hom}(-, X), F)")
    d.obj("F", (3.4, 1.3), "F(X)")
    d.obj("N'", (0.0, 0.0), r"\operatorname{Nat}(\operatorname{Hom}(-, X'), F)")
    d.obj("F'", (3.4, 0.0), "F(X')")
    d.arr("N", "F", r"\theta")
    d.arr("N'", "F'", r"\theta", side="right")
    d.arr("N", "N'", r"- \circ \operatorname{Hom}(-, h)", side="right")
    d.arr("F", "F'", "F(h)")
    a.caption = r"natural in $X$"
    e = Diagram(b, size="footnotesize")
    e.obj("N", (0.0, 1.3), r"\operatorname{Nat}(\operatorname{Hom}(-, X), F)")
    e.obj("F", (3.4, 1.3), "F(X)")
    e.obj("NG", (0.0, 0.0), r"\operatorname{Nat}(\operatorname{Hom}(-, X), G)")
    e.obj("G", (3.4, 0.0), "G(X)")
    e.arr("N", "F", r"\theta")
    e.arr("NG", "G", r"\theta", side="right")
    e.arr("N", "NG", r"\beta \circ -", side="right")
    e.arr("F", "G", r"\beta_X")
    b.caption = r"natural in $F$"
