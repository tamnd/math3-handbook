"""F14, Chapter 3, fig:strd-value. One picture and two choices of brackets.

The program computes both routes for matrices with random integer entries. The tensor product is the Kronecker product,
for which all formal isomorphisms are identities, so it checks the two orders of the parts and the steps.
"""

import numpy as np

from mhb.figlib import FULL, figure

from _f14 import Diagram
from _strings14 import layered, words

LAYERS = [(1, "g", (), ("b",)), (0, "f", ("a", "b"), ("c",))]
assert words(("a", "c"), LAYERS) == [("a", "c"), ("a", "b", "c"), ("c", "c")]

rng = np.random.default_rng(14)
A, B, C = 2, 3, 2
Xf, Xg = rng.integers(-3, 4, (C, A * B)), rng.integers(-3, 4, (B, 1))
one = lambda n: np.eye(n, dtype=int)
left = np.kron(Xf, one(C)) @ np.kron(np.kron(one(A), Xg), one(C))
right = np.kron(Xf, one(C)) @ np.kron(one(A), np.kron(Xg, one(C)))
assert (left == right).all()

ALT = ("On the left a picture: the strand a comes from above, the box g with no strand above it makes a strand b, and "
       "the box f joins a and b to a strand c. A strand c runs on the right. On the right a diagram with two routes "
       "from A tensor C down to C tensor C. The route on the left passes (A tensor I) tensor C and (A tensor B) tensor "
       "C. The route on the right passes A tensor (I tensor C) and A tensor (B tensor C), and an inverse associator "
       "leads from there to (A tensor B) tensor C.")


@figure("f14-strd-value", size=(FULL, 2.7), alt=ALT)
def value(a):
    xs, ys = [(0.0, 2.0), (0.0, 1.1, 2.0), (0.55, 2.0)], (4.2, 2.2, 0.0)
    layered(a, ("a", "c"), LAYERS, xs, ys)
    for x, y, s, pos in ((0.0, 4.2, "a", "above"), (2.0, 4.2, "c", "above"), (1.1, 2.2, "b", "right"),
                         (0.55, 0.0, "c", "below"), (2.0, 0.0, "c", "below")):
        a.label((x, y), s, pos=pos, size="small")
    d = Diagram(a, size="small", label_size="footnotesize")
    x0, x1 = 4.8, 8.8
    objects = {"0": (x0, 4.2, r"A \otimes C"), "1": (x0, 2.8, r"(A \otimes I) \otimes C"),
               "2": (x0, 1.4, r"(A \otimes B) \otimes C"), "3": (x0, 0.0, r"C \otimes C"),
               "4": (x1, 2.8, r"A \otimes (I \otimes C)"), "5": (x1, 1.4, r"A \otimes (B \otimes C)")}
    for key, (x, y, tex) in objects.items():
        d.obj(key, (x, y), tex)
        d.half[key] = (0.5 if key in "03" else 0.95, 0.2)
    d.arr("0", "1", r"\rho^{-1} \otimes 1", side="right")
    d.arr("1", "2", r"(1 \otimes X_g) \otimes 1", side="right", color="accent")
    d.arr("2", "3", r"X_f \otimes 1", side="right", color="accent")
    d.arr("0", "4", r"1 \otimes \lambda^{-1}", offset=0.18)
    d.arr("4", "5", r"1 \otimes (X_g \otimes 1)", color="accent")
    d.arr("5", "2", r"\alpha^{-1}", side="left")
