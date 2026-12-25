"""G2, Chapter 2, fig:ipl-leonardo. A rosette of each kind in Leonardo's theorem.

(a) Five hooked blades, each turned 72 degrees from the last. The group is the cyclic group C5: the program checks that
the blade set is fixed by the rotation by 72 degrees and that no reflection in a line through the centre fixes it.
(b) Five kite petals, each symmetric about its own axis. The group is the dihedral group D5 with the five mirrors
drawn dashed; the program checks that the reflection in each mirror fixes the petal set.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure


def rot(t):
    return np.array([[math.cos(t), -math.sin(t)], [math.sin(t), math.cos(t)]])


def refl(t):
    return np.array([[math.cos(2 * t), math.sin(2 * t)], [math.sin(2 * t), -math.cos(2 * t)]])


BLADE = np.array([[0.22, 0.0], [1.0, 0.0], [1.05, 0.38], [0.8, 0.2], [0.3, 0.16]])
PETAL = np.array([[0.22, 0.0], [0.7, -0.26], [1.05, 0.0], [0.7, 0.26]])
K = [rot(2 * math.pi * k / 5) for k in range(5)]
BLADES = [BLADE @ M.T for M in K]
PETALS = [PETAL @ M.T for M in K]


def same_set(A, B):
    key = lambda S: sorted(tuple(np.round(p, 6)) for V in S for p in V)
    return key(A) == key(B)


r72 = rot(2 * math.pi / 5)
assert same_set(BLADES, [V @ r72.T for V in BLADES])
assert all(not same_set(BLADES, [V @ refl(math.radians(a)).T for V in BLADES]) for a in range(0, 180, 6))
MIRRORS = [math.radians(36 * k) for k in range(5)]
assert all(same_set(PETALS, [V @ refl(a).T for V in PETALS]) for a in MIRRORS)

ALT = ("Two rosettes. (a) Five hooked blades around a centre, each turned 72 degrees from the last, so the pattern "
       "has rotations but no mirror. (b) Five kite shaped petals around a centre, with five dashed mirror lines "
       "through the centre; each line runs along one petal and, on the other side of the centre, between two petals.")


@figure("g2-ipl-leonardo", size=(FULL * 0.7, 1.9), panels=2, share=True, alt=ALT)
def leonardo(a, b):
    for c in (a, b):
        c.view(-1.25, 1.25, -1.2, 1.2)
    for V in BLADES:
        a.region(V, color="accent")
        a.polygon(V, color="accent")
    a.point((0, 0))
    a.caption = r"cyclic $C_5$"
    for t in MIRRORS:
        u = np.array([math.cos(t), math.sin(t)])
        b.segment(-1.18 * u, 1.18 * u, color="muted", dash="dashed", width=0.5)
    for V in PETALS:
        b.region(V, color="accent")
        b.polygon(V, color="accent")
    b.point((0, 0))
    b.caption = r"dihedral $D_5$"
