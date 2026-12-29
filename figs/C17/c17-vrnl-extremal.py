"""C17, Chapter 6, fig:vrnl-extremal. Two disks that touch, and a small push that separates them.

A is the closed disk of radius 1 about (-1, 0) and B the one about (1, 0); they meet only at 0. The outer unit normal
of A at 0 is v = (1, 0), and that of B is -v. After the push a_k = (0.3, 0) the disk A - a_k has its centre at
(-1.3, 0), at the distance 2.3 > 2 from the centre of B, so it misses B. The program checks these facts.
"""

import numpy as np

from mhb.figlib import FULL, figure

CA, CB, R = np.array([-1.0, 0.0]), np.array([1.0, 0.0]), 1.0
PUSH = np.array([0.3, 0.0])
V = np.array([1.0, 0.0])
assert abs(np.linalg.norm(CA - CB) - 2 * R) < 1e-12                       # A and B touch
assert np.allclose((np.zeros(2) - CA) / R, V) and np.allclose((np.zeros(2) - CB) / R, -V)
assert np.linalg.norm((CA - PUSH) - CB) > 2 * R                            # A - a_k misses B
T = np.linspace(0, 2 * np.pi, 145)


def disk(c):
    return [(c[0] + R * np.cos(t), c[1] + R * np.sin(t)) for t in T[:-1]]


ALT = ("Two panels at one scale. Left: two shaded disks side by side that touch at one point; at that point an "
       "arrow v points to the right into the right disk, and an arrow -v points to the left. Right: the left disk is "
       "moved a little to the left and drawn dashed, and a small gap now separates it from the right disk.")


@figure("c17-vrnl-extremal", size=(FULL, 1.9), panels=2, alt=ALT)
def extremal(left, right):
    for c, shift in ((left, np.zeros(2)), (right, PUSH)):
        c.view(-2.55, 2.15, -1.15, 1.15)
        c.region(disk(CA - shift), color="accent", edge="accent" if not shift.any() else None)
        c.region(disk(CB), color="muted", edge="ink")
        c.label(CB, "B", pos="center")
    left.arrow((0, 0), (0.75, 0), color="ink", width=1.0)
    left.arrow((0, 0), (-0.75, 0), color="ink", width=1.0)
    left.label((0.75, 0), "v", pos="above", gap=3)
    left.label((-0.75, 0), "-v", pos="above", gap=3)
    left.point((0, 0), r=1.4)
    left.label(CA, "A", pos="center")
    left.caption = "touching"
    right.circle(CA - PUSH, R, color="accent", dash="dashed", width=0.8)
    right.label(CA - PUSH, "A - a_k", pos="center")
    right.caption = "after the push"
