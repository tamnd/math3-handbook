"""F6, Chapter 10, fig:mcc-pentagon. The pentagon of a monoidal category, and the pentagon in Vect_Q on the dimensions 1, 2, 2 and 3.

(a) The five ways to bracket A ⊗ B ⊗ C ⊗ D, written A B for A ⊗ B, joined by associators. The two paths from ((A ⊗ B) ⊗
C) ⊗ D to A ⊗ (B ⊗ (C ⊗ D)) are equal. (b) For U, V, W and X of dimensions 1, 2, 2 and 3, the basis vector with the
indices (i, k, l, m) has the same place in the Kronecker order of each bracketing. So each associator has the identity
matrix of size 12. The program follows the 12 basis vectors along both paths as nested pairs, and checks that the paths
agree and that the five orders agree.
"""

from itertools import product

from mhb.figlib import FULL, figure

from _f6 import Diagram

DIMS = (1, 2, 2, 3)


def assoc(t):
    """((a, b), c) ↦ (a, (b, c)) on a nested pair."""
    (a, b), c = t
    return (a, (b, c))


def left(f, t):            # f ⊗ 1 on a pair
    return (f(t[0]), t[1])


def right(f, t):           # 1 ⊗ f on a pair
    return (t[0], f(t[1]))


def dim(t):
    return DIMS[t] if isinstance(t, int) else dim(t[0]) * dim(t[1])


def place(shape, v):
    """The place of a nested pair of indices v in the Kronecker order of the bracketing shape."""
    if isinstance(shape, int):
        return v
    return place(shape[0], v[0]) * dim(shape[1]) + place(shape[1], v[1])


shapes = [(((0, 1), 2), 3), ((0, 1), (2, 3)), (0, (1, (2, 3))), ((0, (1, 2)), 3), (0, ((1, 2), 3))]
for i, k, l, m in product(*(range(n) for n in DIMS)):
    v = (((i, k), l), m)
    top = assoc(assoc(v))
    bottom = right(assoc, assoc(left(assoc, v)))
    assert top == bottom == (i, (k, (l, m)))
    flat = {s: (i, k, l, m) for s in shapes}
    nest = {shapes[0]: v, shapes[1]: ((i, k), (l, m)), shapes[2]: top, shapes[3]: ((i, (k, l)), m),
            shapes[4]: (i, ((k, l), m))}
    assert len({place(s, nest[s]) for s in shapes}) == 1
    assert place(shapes[0], v) == ((i * 2 + k) * 2 + l) * 3 + m == 12 * i + 6 * k + 3 * l + m
assert dim(shapes[0]) == 12

ALT = ("Left: a pentagon of five objects, the five bracketings of A, B, C, D, with associator arrows: two along the "
       "top from the left corner to the right corner, and three along the bottom. Right: the five bracketings of U, V, "
       "W, X, each with the formula for the place of the basis vector with indices i, k, l, m, all equal to 12 i + 6 k "
       "+ 3 l + m.")



@figure("f6-mcc-pentagon", size=(FULL, 2.4), panels=2, alt=ALT)
def pentagon(a, b):
    d = Diagram(a, size="small", label_size="scriptsize")
    d.obj("P1", (0.5, 1.2), "((AB)C)D")
    d.obj("P5", (2.2, 2.2), "(AB)(CD)")
    d.obj("P4", (3.9, 1.2), "A(B(CD))")
    d.obj("P2", (0.85, 0.0), "(A(BC))D")
    d.obj("P3", (3.55, 0.0), "A((BC)D)")
    d.arr("P1", "P5", r"\alpha_{AB, C, D}")
    d.arr("P5", "P4", r"\alpha_{A, B, CD}")
    d.arr("P1", "P2", r"\alpha_{A, B, C} \otimes 1", side="right")
    d.arr("P2", "P3", r"\alpha_{A, BC, D}", side="right")
    d.arr("P3", "P4", r"1 \otimes \alpha_{B, C, D}", side="right")
    a.caption = "the pentagon"
    rows = [("((UV)W)X", r"((2i + k)2 + l)3 + m"),
            ("(UV)(WX)", r"(2i + k)6 + (3l + m)"),
            ("(U(VW))X", r"(4i + 2k + l)3 + m"),
            ("U((VW)X)", r"12i + (2k + l)3 + m"),
            ("U(V(WX))", r"12i + 6k + (3l + m)")]
    for r, (s, f) in enumerate(rows):
        y = 2.1 - 0.47 * r
        b.label((1.6, y), s, size="scriptsize", pos="left")
        b.label((1.9, y), f, size="scriptsize", pos="right")
    b.label((1.75, -0.35), r"\text{each is } 12i + 6k + 3l + m", size="scriptsize", pos="center", color="accent")
    b.caption = r"dimensions $1, 2, 2, 3$"
