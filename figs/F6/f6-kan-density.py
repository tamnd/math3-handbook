"""F6, Chapter 11, fig:kan-density. A presheaf P on the category 2 as a colimit of representables.

(a) The category of elements el(P) of the presheaf P with P(1) = {a}, P(0) = {b, c} and P(u)(a) = b, for the morphism
u : 0 → 1. It has the objects (0, b), (0, c) and (1, a), and one morphism that is not an identity, u : (0, b) → (1, a).
(b) The representables y(0), y(0) and y(1), one for each object of el(P). The copy of y(0) at (0, b) is glued to y(1)
along y(u), and the copy at (0, c) stays apart. The program computes the colimit at each object, and finds 2 elements at
0 and 1 element at 1.
"""

from mhb.figlib import FULL, figure

from _f6 import Diagram

OBJ = (0, 1)
MOR = {"1_0": (0, 0), "1_1": (1, 1), "u": (0, 1)}             # name: (source, target)


def comp(g, f):
    """g ∘ f in the category 2."""
    assert MOR[f][1] == MOR[g][0]
    return f if g.startswith("1_") else g


def hom(x, y):
    return [m for m, st in MOR.items() if st == (x, y)]


P = {0: ["b", "c"], 1: ["a"]}
P_MAP = {"1_0": {"b": "b", "c": "c"}, "1_1": {"a": "a"}, "u": {"a": "b"}}   # P(f) : P(target) → P(source)
EL_OBJ = [(c, p) for c in OBJ for p in P[c]]
EL_MOR = [(f, (MOR[f][0], P_MAP[f][p]), (MOR[f][1], p)) for f in MOR for p in P[MOR[f][1]]]
assert EL_OBJ == [(0, "b"), (0, "c"), (1, "a")]
assert [m for m in EL_MOR if not m[0].startswith("1_")] == [("u", (0, "b"), (1, "a"))]

for d in OBJ:                                                  # the colimit of y π at the object d
    elems = [(cp, f) for cp in EL_OBJ for f in hom(d, cp[0])]  # y(c)(d) = 2(d, c)
    parent = {x: x for x in elems}

    def find(x):
        while parent[x] != x:
            x = parent[x]
        return x
    for f, src, tgt in EL_MOR:                                 # y(f) sends g ∈ y(src)(d) to f ∘ g ∈ y(tgt)(d)
        for g in hom(d, src[0]):
            parent[find((src, g))] = find((tgt, comp(f, g)))
    classes = {find(x) for x in elems}
    image = {r: {P_MAP[f][p] for (c, p), f in elems if find(((c, p), f)) == r} for r in classes}
    assert all(len(v) == 1 for v in image.values())            # the map is well defined on classes
    assert sorted(v.pop() for v in image.values()) == sorted(P[d])  # and a bijection onto P(d)
    assert len(classes) == (2 if d == 0 else 1)
for c, p in EL_OBJ:                                            # naturality along u : 0 → 1
    for f in hom(1, c):
        assert P_MAP["u"][P_MAP[f][p]] == P_MAP[comp(f, "u")][p]

ALT = ("Left: three nodes, (0, b) and (0, c) on the left and (1, a) on the right, with one arrow u from (0, b) to "
       "(1, a). Right: three boxes y of 0, y of 0 and y of 1. Each box has a dot for its element at 0, and the box y "
       "of 1 has a second dot for its element at 1. A dashed accent line joins the dot of the first box to the dot u "
       "of the third box.")


@figure("f6-kan-density", size=(FULL, 1.9), panels=2, alt=ALT)
def density_fig(a, b):
    d = Diagram(a, size="small")
    d.obj("b", (0.0, 1.0), "(0, b)")
    d.obj("c", (0.0, 0.0), "(0, c)")
    d.obj("a", (2.0, 1.0), "(1, a)")
    d.arr("b", "a", "u")
    a.caption = r"$\operatorname{el}(P)$"
    boxes = [(r"\mathsf{y}(0)", {0: "1_0"}), (r"\mathsf{y}(0)", {0: "1_0"}), (r"\mathsf{y}(1)", {0: "u", 1: "1_1"})]
    at = {}
    for k, (name, elems) in enumerate(boxes):
        x = 1.2 * k
        b.rounded_rect(x - 0.4, -0.2, x + 0.4, 1.2, 0.08, color="muted")
        b.label((x, 1.45), name, pos="center", size="scriptsize")
        for obj, e in elems.items():
            at[(k, obj)] = (x, 0.25 + 0.7 * obj)
            b.point(at[(k, obj)], e, pos="right", size="scriptsize")
    b.label((-0.55, 0.25), "0", pos="center", size="scriptsize", color="muted")
    b.label((-0.55, 0.95), "1", pos="center", size="scriptsize", color="muted")
    b.path([at[(0, 0)], (1.2, -0.4), at[(2, 0)]], color="accent", dash="dashed", smooth=True)
    b.caption = r"$P$ as a colimit of representables"
