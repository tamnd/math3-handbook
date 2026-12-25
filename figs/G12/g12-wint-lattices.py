"""G12, Chapter 9, fig:wint-lattices.

The root lattice and the weight lattice of SU(3), with the cone of the dominant weights.

The program checks that a omega_1 + b omega_2 is a sum of roots exactly if a - b is divisible by 3, and that the dominant
weights are the points of P in the closed cone of omega_1 and omega_2.
"""

import numpy as np

from _wint import A1, A2, ROOTS, W1, W2, flat, lattice
from mhb.figlib import figure, tint

R = 3.35
PTS = lattice(R)
for a, b, v in PTS:
    k = np.linalg.lstsq(np.stack([A1, A2], axis=1), v, rcond=None)[0]
    assert np.allclose(k, np.round(k)) == ((a - b) % 3 == 0)
    assert (a >= 0 and b >= 0) == all(v @ r > -1e-9 for r in ROOTS)
U1, U2 = flat(W1) / np.linalg.norm(W1), flat(W2) / np.linalg.norm(W2)
assert np.isclose(U1 @ U2, 0.5)
ALT = ("A triangular lattice of small dots with every third dot large. A cone with an angle of 60 degrees at the origin is "
       "shaded. Two arrows from the origin end at large dots outside the cone.")


@figure("g12-wint-lattices", size=(4.0, 3.5), alt=ALT)
def picture(c):
    t = np.linspace(0, 1, 41)[:, None]
    arc = (1 - t) * U1 + t * U2
    arc = (R + 0.25) * arc / np.linalg.norm(arc, axis=1)[:, None]
    c.path([(0, 0), *arc], closed=True, color=None, fill=tint("accent", 0.8), layer=0)
    for a, b, v in PTS:
        root = (a - b) % 3 == 0
        c.point(flat(v), color="ink" if root else "muted", r=2.4 if root else 1.1)
    for v, name, pos in ((A1, r"\alpha_1", "below"), (A2, r"\alpha_2", "above")):
        c.path([(0, 0), flat(v)], color="accent", width=1.2, arrow="->")
        c.label(flat(v), name, pos=pos, gap=5)
    c.label((0, 0), "0", pos="below left", gap=4)
    c.label(flat(W1), r"\omega_1", pos="right", gap=4)
    c.label(flat(W2), r"\omega_2", pos="above right", gap=3)
