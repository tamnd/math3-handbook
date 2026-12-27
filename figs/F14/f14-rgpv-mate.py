"""F14, Chapter 6, fig:rgpv-mate. The mate of a morphism, and the mate of a composite.

The program computes the mates of two integer matrices from the picture, with the dual bases, and checks that the mate
of g f is f^* g^*. It also checks the types of the turns.
"""

import numpy as np

from mhb.figlib import FULL, figure

from _rigid14 import TOP, bent, places, zigzag_types
from _strings14 import box, strand

F, G = np.array([[1, 2], [0, 1], [3, 1]]), np.array([[2, 0, 1], [1, 1, 0]])   # f: K^2 → K^3 and g: K^3 → K^2


def mate(f):
    """The matrix of (ev ⊗ 1)(1 ⊗ f ⊗ 1)(1 ⊗ coev), a sum over the index of the turn at the top."""
    m, n = f.shape
    ev, coev = np.eye(m, dtype=int), np.eye(n, dtype=int)
    return np.einsum("yz,zx,xw->wy", ev, f, coev)


assert (mate(G @ F) == mate(F) @ mate(G)).all()
for names in (("Y^*", "Y", "Y^*"), ("Z^*", "Z", "Z^*", "Z", "Z^*")):
    zigzag_types(names)

MID = TOP / 2
ALT = ("Two equations between pictures. In the first one a strand Y star comes from above on the left, turns up, goes up "
       "through a box f, where it has the name Y below the box and X above it, turns down and leaves below on the right "
       "as X star. It is equal to a straight strand with a box f star, Y star above and X star below. In the second one "
       "a strand Z star turns up through the box g, turns down as Y star, turns up through the box f, and turns down as "
       "X star. It is equal to a strand that turns up once and goes up through g and then through f.")


@figure("f14-rgpv-mate", size=(FULL, 2.0), alt=ALT)
def mate_picture(a):
    def name(x, y, tex):
        a.label((x, y), tex, pos="right", size="small")

    xs = places(3)
    strand(a, bent(xs))
    box(a, (xs[1], MID), "f")
    name(xs[0] - 0.62, 2.6, "Y^*")
    name(xs[1], MID + 0.42, "X")
    name(xs[1], MID - 0.42, "Y")
    name(xs[2], 0.3, "X^*")
    a.label((3.45, MID), "=", pos="center", size="small")
    strand(a, [(4.2, TOP), (4.2, 0.0)])
    box(a, (4.2, MID), "f^*")
    name(4.2, 2.6, "Y^*")
    name(4.2, 0.4, "X^*")

    xs = places(5, 5.5)
    strand(a, bent(xs))
    box(a, (xs[1], MID), "g")
    box(a, (xs[3], MID), "f")
    name(xs[0] - 0.62, 2.6, "Z^*")
    name(xs[1], MID + 0.42, "Y")
    name(xs[1], MID - 0.42, "Z")
    name(xs[2], MID, "Y^*")
    name(xs[3], MID + 0.42, "X")
    name(xs[3], MID - 0.42, "Y")
    name(xs[4], 0.3, "X^*")
    a.label((10.6, MID), "=", pos="center", size="small")
    xs = places(3, 10.6)
    strand(a, bent(xs))
    box(a, (xs[1], MID + 0.36), "f")
    box(a, (xs[1], MID - 0.36), "g")
    name(xs[0] - 0.62, 2.6, "Z^*")
    name(xs[2], 0.3, "X^*")
