"""F1, Chapter 4, fig:de-morgan-sets. De Morgan's law for two sets: the complement of the union is the
intersection of the complements.

(a) A union B. (b) Its complement, the part of U outside both circles. (c) The complement of A (the part of U
outside A) and the complement of B, each in a light tint; where both tints lie, the shade is strong, and that region
is the region of (b). The method: the regions come from region_loops of _f1.py, and the program checks on a grid
that "outside A and outside B" and "not in A union B" pick the same points.
"""

import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from _f1 import fill_outside, inside, outlines, shade  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

CIRCLES = [((0.0, 0.0), 1.0), ((1.15, 0.0), 1.0)]
BOX = (-1.35, 2.5, -1.3, 1.3)
for x in np.linspace(BOX[0], BOX[1], 50):
    for y in np.linspace(BOX[2], BOX[3], 50):
        a, b = inside(CIRCLES[0], (x, y)), inside(CIRCLES[1], (x, y))
        assert (not (a or b)) == ((not a) and (not b))

ALT = ("Three panels with two circles A and B in a frame U. (a) both circles shaded. (b) the part of the frame "
       "outside both circles shaded. (c) the part outside A and the part outside B lightly shaded; they overlap "
       "with a strong shade exactly outside both circles.")


@figure("f1-de-morgan-sets", size=(FULL, 1.55), panels=3, alt=ALT)
def de_morgan(a, b, c):
    for pat in ((True, False), (True, True), (False, True)):
        shade(a, CIRCLES, pat)
    fill_outside(b, CIRCLES, BOX, k=0.6)
    fill_outside(c, CIRCLES, BOX, k=0.6)
    shade(c, CIRCLES, (True, False), k=0.88)     # outside B only: in B^c, not in A^c
    shade(c, CIRCLES, (False, True), k=0.88)     # outside A only
    for cv in (a, b, c):
        outlines(cv, CIRCLES, BOX, names=("A", "B", "U"), name_at=((-0.55, 0.62), (1.72, 0.62), (2.27, 1.07)))
    a.caption = r"$A \cup B$"
    b.caption = r"$(A \cup B)^{c}$"
    c.caption = r"$A^{c}$ and $B^{c}$; strong: $A^{c} \cap B^{c}$"
