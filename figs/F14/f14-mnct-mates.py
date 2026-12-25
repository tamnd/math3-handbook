"""F14, Chapter 1, fig:mnct-mates. The lax structure of a right adjoint from the oplax structure of the left adjoint.

The top row and the right side of the square are η, R(ψ) and R(ε ⊗ ε), and the slanted arrow is their composite φ.
The lower row follows a pair (v, w) for the free vector space functor and the forgetful functor. The program computes
this over the field with two elements: a vector of the free space is a finite set of basis elements, and ε sends it to
its sum. It checks that the composite sends (v, w) to v ⊗ w.
"""

from itertools import product

from mhb.figlib import FULL, figure

from _f14 import Diagram

V = list(product(range(2), repeat=2))                  # the vectors of F_2^2
W = list(product(range(2), repeat=3))                  # the vectors of F_2^3
eta = lambda x: frozenset({x})                         # x ↦ e_x
tensor = lambda v, w: tuple(a * b % 2 for a in v for b in w)


def eps_eps(t):
    """ε ⊗ ε on a sum of tensors e_v ⊗ e_w, given as a set of pairs."""
    out = (0,) * 6
    for v, w in t:
        out = tuple((a + b) % 2 for a, b in zip(out, tensor(v, w)))
    return out


for v, w in product(V, W):
    basis_vector = eta((v, w))                         # e_{(v, w)}
    split = frozenset(basis_vector)                    # ψ: e_{(v, w)} ↦ e_v ⊗ e_w
    assert eps_eps(split) == tensor(v, w)

ALT = ("Above: a row of arrows from RX times RY by eta to RL(RX times RY) and by R psi to R(LRX times LRY), and an arrow "
       "down by R(epsilon times epsilon) to R(X times Y). A slanted arrow phi goes from the first object to the last. "
       "Below: the pair (v, w) goes to the basis vector e with index (v, w), to e_v tensor e_w, and to v tensor w.")


@figure("f14-mnct-mates", size=(FULL, 2.3), alt=ALT)
def mates(a):
    d = Diagram(a, size="small", label_size="footnotesize")
    d.obj("1", (0.0, 2.5), r"RX \otimes RY")
    d.obj("2", (3.6, 2.5), r"RL(RX \otimes RY)")
    d.obj("3", (7.9, 2.5), r"R(LRX \otimes LRY)")
    d.obj("4", (7.9, 1.0), r"R(X \otimes Y)")
    d.half.update({"1": (0.6, 0.17), "2": (0.85, 0.17), "3": (0.9, 0.17), "4": (0.6, 0.17)})
    d.arr("1", "2", r"\eta")
    d.arr("2", "3", r"R(\psi)")
    d.arr("3", "4", r"R(\varepsilon \otimes \varepsilon)")
    d.arr("1", "4", r"\varphi", side="right", color="accent")
    a.segment((-0.9, 0.42), (9.3, 0.42), color="light", width=0.5)
    e = Diagram(a, size="small", label_size="footnotesize")
    xs = (0.0, 2.6, 5.2, 7.9)
    for i, (x, t) in enumerate(zip(xs, (r"(v, w)", r"e_{(v, w)}", r"e_v \otimes e_w", r"v \otimes w"))):
        e.obj(str(i), (x, 0.0), t)
        e.half[str(i)] = (0.4, 0.17)
    for i in range(3):
        p, q = e.at[str(i)], e.at[str(i + 1)]
        e.arr(str(i), str(i + 1))
        s = p[0] + e.half[str(i)][0] + 0.06
        a.segment((s, -0.07), (s, 0.07), width=0.8)      # the bar of ↦
