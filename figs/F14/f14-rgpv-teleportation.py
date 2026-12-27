"""F14, Chapter 6, fig:rgpv-teleportation. Teleportation as one bent strand with two boxes.

The program checks the statement for one quantum bit: for each of the four matrices of Pauli the state after the
measurement has the square length 1/4, and Bob's box gives the state v back.
"""

import numpy as np

from mhb.figlib import FULL, figure

from _rigid14 import TOP, bent, places
from _strings14 import box, strand

U = [np.eye(2), np.array([[0, 1], [1, 0]]), np.array([[0, -1j], [1j, 0]]), np.diag([1, -1])]
OMEGA = np.eye(2)                                      # the matrix of the vector sum of e_j ⊗ e_j
v = np.array([0.6, 0.8])
state = np.einsum("a,bc->abc", v, OMEGA) / np.sqrt(2)
total = 0.0
for u in U:
    b = u @ OMEGA / np.sqrt(2)                         # the vector (u ⊗ 1) of the shared pair
    s = np.einsum("ab,abc->c", b.conj(), state)
    p = np.linalg.norm(s) ** 2
    assert abs(p - 0.25) < 1e-12
    assert np.allclose(u @ (s / np.sqrt(p)), v)
    total += p
assert abs(total - 1) < 1e-12

ALT = ("An equation of three pictures. In the first one a box v stands at the top left. Its strand goes down, turns up at "
       "the bottom, goes up through a box U k dagger, turns down at the top and goes down on the right through a box U k. "
       "A broken line separates Alice, with the two left pieces, from Bob, with the right piece. In the second picture "
       "the strand is straight, with the boxes v, U k dagger and U k from top to bottom. In the third one it is straight "
       "with the box v only.")


@figure("f14-rgpv-teleportation", size=(FULL, 2.1), alt=ALT)
def teleportation(a):
    xs = [0.6, 1.7, 2.9]
    strand(a, bent(xs))
    a.path([(2.3, 2.0), (2.3, -0.4)], color="muted", width=0.6, dash="dashed")
    box(a, (xs[0], TOP), "v", color="ink")
    box(a, (xs[1], 1.5), r"U_k^\dagger", w=0.7, h=0.5)
    box(a, (xs[2], 0.85), "U_k", w=0.7, h=0.5)
    a.text((1.15, -0.3), "Alice", size="small")
    a.text((2.9, -0.3), "Bob", size="small")
    a.label((4.4, 1.5), "=", pos="center", size="small")
    strand(a, [(5.6, TOP), (5.6, 0.0)])
    box(a, (5.6, TOP), "v", color="ink")
    box(a, (5.6, 1.95), r"U_k^\dagger", w=0.7, h=0.5)
    box(a, (5.6, 0.85), "U_k", w=0.7, h=0.5)
    a.label((6.8, 1.5), "=", pos="center", size="small")
    strand(a, [(7.8, TOP), (7.8, 0.0)])
    box(a, (7.8, TOP), "v", color="ink")
