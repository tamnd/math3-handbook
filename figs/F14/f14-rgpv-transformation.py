"""F14, Chapter 6, fig:rgpv-transformation. The inverse of the component of a monoidal natural transformation.

The program checks the two steps with matrices. For spaces of the dimension 2 the pair (t, s) of matrices on X and X^*
respects the evaluations exactly if s^T t = 1, and then the picture on the left is the inverse of t.
"""

import numpy as np

from mhb.figlib import FULL, figure

from _rigid14 import TOP, bent, places, zigzag_types
from _strings14 import box, strand

T = np.array([[2, 1], [1, 1]])
S = np.array([[1, -1], [-1, 2]])                       # the component at the dual
assert (S.T @ T == np.eye(2)).all()                    # ev (s ⊗ t) = ev
K = np.einsum("ax,yx,yb->ab", np.eye(2, dtype=int), S, np.eye(2, dtype=int))   # coev, then s, then ev
assert (K @ T == np.eye(2)).all() and (T @ K == np.eye(2)).all()
zigzag_types(("X", "X^*", "X"), "right")

MID = TOP / 2
ALT = ("Left: a strand comes from above on the right as G of X, turns up at the bottom, goes up through a box theta at X "
       "star, turns down and leaves below on the left as F of X. Right: an equation of three pictures. In the first one "
       "the strand comes from above as F of X and has a box theta at X on its right piece, beside the box theta at X "
       "star on its middle piece. The second one is the same bent strand without boxes. The third one is a straight "
       "strand F of X.")


@figure("f14-rgpv-transformation", size=(FULL, 2.0), alt=ALT)
def transformation(a):
    def name(x, y, tex, pos="right"):
        a.label((x, y), tex, pos=pos, size="small")

    def left_strand(x0, boxes, top):
        xs = [x0 + 0.6, x0 + 1.6, x0 + 2.6]
        strand(a, bent(xs, "right"))
        if boxes:
            box(a, (xs[1], MID), r"\theta_{X^*}", w=0.72)
        if boxes == 2:
            box(a, (xs[2], MID), r"\theta_X", w=0.72)
        name(xs[2], 2.7, top)
        name(xs[0], 0.3, "F(X)")
        return xs

    left_strand(-0.4, 1, "G(X)")
    left_strand(4.2, 2, "F(X)")
    a.label((8.0, MID), "=", pos="center", size="small")
    left_strand(8.0, 0, "F(X)")
    a.label((11.8, MID), "=", pos="center", size="small")
    strand(a, [(12.6, TOP), (12.6, 0.0)])
    name(12.6, MID, "F(X)")
