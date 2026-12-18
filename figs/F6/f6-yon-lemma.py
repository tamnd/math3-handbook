"""F6, Chapter 4, fig:yon-lemma. The square in the proof of the Yoneda lemma.

Left: the naturality square of α: Hom(−, X) ⇒ F for f: Y → X. Right: the same square on elements; 1_X goes to
x = α_X(1_X) along the top and to f down the left side, so α_Y(f) = F(f)(x). The program takes 200 random graphs as
presheaves on the parallel pair u, v: 0 → 1 (F(0) the vertices, F(1) the edges, F(u) the source and F(v) the
target), lists every natural transformation from Hom(−, 0) and from Hom(−, 1) by a search, and checks that there are
|F(X)| of them and that each one satisfies α_Y(f) = F(f)(α_X(1_X)).
"""

import random
from itertools import product

from mhb.figlib import FULL, figure

from _f6 import Diagram

# The parallel pair: the morphisms are named by strings; HOM[(y, x)] lists the morphisms y → x.
HOM = {(0, 0): ["1_0"], (1, 1): ["1_1"], (0, 1): ["u", "v"], (1, 0): []}


def comp(h, f):
    """h ∘ f in the parallel pair: one of them is an identity."""
    return f if h.startswith("1_") else h


def act(F, f, e):
    """F(f)(e) for a graph F = (V, E, src, tgt): F(u) = src, F(v) = tgt."""
    V, E, src, tgt = F
    return e if f.startswith("1_") else (src if f == "u" else tgt)[e]


def size(F, x):
    return F[0] if x == 0 else F[1]


def nats(F, X):
    """All natural transformations Hom(−, X) ⇒ F, as dicts from the morphisms h: y → X to elements of F(y)."""
    dom = [(y, h) for y in (0, 1) for h in HOM[(y, X)]]
    out = []
    for vals in product(*[range(size(F, y)) for y, _ in dom]):
        a = {h: v for (y, h), v in zip(dom, vals)}
        if all(a[comp(h, f)] == act(F, f, a[h]) for f in ("u", "v") for h in HOM[(1, X)]):
            out.append(a)
    return out


def random_graph(r):
    nv = r.randrange(4)
    ne = r.randrange(4) if nv else 0
    return (nv, ne, [r.randrange(nv) for _ in range(ne)], [r.randrange(nv) for _ in range(ne)])


r = random.Random(4)
for _ in range(200):
    F = random_graph(r)
    for X in (0, 1):
        ns = nats(F, X)
        assert len(ns) == size(F, X)
        for a in ns:
            x = a["1_%d" % X]
            assert all(a[f] == act(F, f, x) for y in (0, 1) for f in HOM[(y, X)])

ALT = ("Two squares. Left: Hom(X, X) to F(X) by alpha X along the top, Hom(Y, X) to F(Y) by alpha Y along the bottom, "
       "with down arrows precompose with f and F(f). Right: 1 X maps to x along the top, f maps to F(f)(x) along the "
       "bottom, with 1 X going down to f and x going down to F(f)(x).")


@figure("f6-yon-lemma", size=(FULL, 1.9), panels=2, alt=ALT)
def lemma(a, b):
    d = Diagram(a)
    d.obj("HX", (0.0, 1.3), r"\operatorname{Hom}(X, X)")
    d.obj("FX", (2.6, 1.3), "F(X)")
    d.obj("HY", (0.0, 0.0), r"\operatorname{Hom}(Y, X)")
    d.obj("FY", (2.6, 0.0), "F(Y)")
    d.arr("HX", "FX", r"\alpha_X")
    d.arr("HY", "FY", r"\alpha_Y", side="right")
    d.arr("HX", "HY", r"- \circ f", side="right")
    d.arr("FX", "FY", "F(f)")
    a.caption = "the naturality square"
    e = Diagram(b)
    e.obj("1", (0.0, 1.3), "1_X")
    e.obj("x", (2.4, 1.3), "x")
    e.obj("f", (0.0, 0.0), "f")
    e.obj("Ffx", (2.4, 0.0), "F(f)(x)", color="accent")
    e.arr("1", "x", r"\alpha_X")
    e.arr("f", "Ffx", r"\alpha_Y", side="right", color="accent")
    e.arr("1", "f", "", color="muted")
    e.arr("x", "Ffx", "", color="muted")
    b.caption = "on elements"
