"""F6, Chapter 4, fig:yon-embedding. The Yoneda embedding of the category 2.

Left: the category 2 with the objects 0, 1 and the morphism a: 0 → 1. Right: its image. Each presheaf F is drawn as
two sets, F(1) above and F(0) below, with the map F(a) down. y(0) is ∅ above {1_0}; y(1) is {1_1} above {a}. The
accent arrow is y(a) = Hom(−, a), with the component 1_0 ↦ a at 0. The program lists the natural transformations
between y(0) and y(1), in both directions and from each to itself, by a search, and finds 1, 0, 1 and 1, the sizes
of the hom-sets of 2.
"""

from itertools import product

from mhb.figlib import FULL, figure

from _f6 import Diagram

# The category 2: morphisms 1_0, 1_1, a: 0 → 1.
SRC = {"1_0": 0, "1_1": 1, "a": 0}
TGT = {"1_0": 0, "1_1": 1, "a": 1}


def comp(g, f):
    return f if g.startswith("1_") else g


def y(x):
    """The presheaf Hom(−, x): its sets and its maps, F(f)(h) = h ∘ f."""
    sets = {z: [h for h in SRC if SRC[h] == z and TGT[h] == x] for z in (0, 1)}
    maps = {f: {h: comp(h, f) for h in sets[TGT[f]]} for f in SRC}
    return sets, maps


def nats(F, G):
    (FS, FM), (GS, GM) = F, G
    dom = [(z, e) for z in (0, 1) for e in FS[z]]
    out = []
    for vals in product(*[GS[z] for z, _ in dom]):
        a = dict(zip(dom, vals))
        if all(a[(SRC[f], FM[f][e])] == GM[f][a[(TGT[f], e)]] for f in SRC for e in FS[TGT[f]]):
            out.append(a)
    return out


counts = {(x, w): len(nats(y(x), y(w))) for x in (0, 1) for w in (0, 1)}
assert counts == {(0, 1): 1, (1, 0): 0, (0, 0): 1, (1, 1): 1}
assert all(counts[(x, w)] == len([h for h in SRC if SRC[h] == x and TGT[h] == w]) for x in (0, 1) for w in (0, 1))
ya = nats(y(0), y(1))[0]
assert ya == {(0, "1_0"): "a"}

ALT = ("Left: two objects 0 and 1 with an arrow a from 0 to 1. Right: two columns. The first column has the empty "
       "set above the set containing 1 sub 0; the second has the set containing 1 sub 1 above the set containing a. "
       "Accent arrows go from the first column to the second, and the lower one is labelled 1 sub 0 maps to a.")


@figure("f6-yon-embedding", size=(FULL, 1.8), panels=2, ratios=(0.6, 1.4), alt=ALT)
def embedding(a, b):
    d = Diagram(a)
    d.obj("0", (0.0, 0.0), "0")
    d.obj("1", (1.4, 0.0), "1")
    d.arr("0", "1", "a")
    a.caption = r"the category $\mathsf{2}$"
    e = Diagram(b)
    e.obj("01", (0.0, 1.3), r"\varnothing")
    e.obj("00", (0.0, 0.0), r"\{1_0\}")
    e.obj("11", (2.6, 1.3), r"\{1_1\}")
    e.obj("10", (2.6, 0.0), r"\{a\}")
    e.arr("01", "00", "", color="muted")
    e.arr("11", "10", "", color="muted")
    e.arr("01", "11", "", color="accent")
    e.arr("00", "10", r"1_0 \mapsto a", side="right", color="accent")
    b.label((0.0, 1.85), r"\mathsf{y}(0)", pos="center", size="small")
    b.label((2.6, 1.85), r"\mathsf{y}(1)", pos="center", size="small")
    b.caption = r"its image, $F(1)$ above $F(0)$"
