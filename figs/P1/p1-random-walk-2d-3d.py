"""P1, Chapter 12, fig:random-walk-2d-3d. The simple random walk in the plane and in space, 5000 steps each.

Each step goes to one of the 4 neighbours in the plane, or one of the 6 neighbours in space, with equal
probability, from numpy's default generator with the seed 3 (the plane walk first). Panel (b) is drawn with an
orthographic camera from the azimuth -55 and the elevation 22 degrees, as in the figures of space in A1. The dot is
the start. The program checks the counts the text quotes: the plane walk comes back to its start 5 times in 5000
steps, and the walk in space does not come back. The mean numbers of returns are about (1/pi) ln n in the plane, and
tend to 0.516 in space, so the counts are typical.
"""

import numpy as np

from mhb.figlib import FULL, figure, style
from mhb.figlib.space import Camera

STEPS = 5000
RNG = np.random.default_rng(3)
E2 = np.array([[1, 0], [-1, 0], [0, 1], [0, -1]])
E3 = np.array([[1, 0, 0], [-1, 0, 0], [0, 1, 0], [0, -1, 0], [0, 0, 1], [0, 0, -1]])
W2 = np.vstack([[0, 0], np.cumsum(E2[RNG.integers(0, 4, STEPS)], axis=0)])
W3 = np.vstack([[0, 0, 0], np.cumsum(E3[RNG.integers(0, 6, STEPS)], axis=0)])
R2 = int((np.abs(W2[1:]).sum(1) == 0).sum())
R3 = int((np.abs(W3[1:]).sum(1) == 0).sum())
assert (R2, R3) == (5, 0), (R2, R3)
CAM = Camera(-55, 22)
ALT = ("Two panels. (a) A tangled path of 5000 unit steps on the square grid, starting at a dot near its lower left "
       "corner. (b) A path of 5000 unit steps in space drawn in perspective, with three axes, wandering away from "
       "the dot at its start.")


@figure("p1-random-walk-2d-3d", size=(FULL, 2.6), panels=2, share=False, aspect="equal", alt=ALT)
def walks(a, b):
    a.path([tuple(p) for p in W2], color="accent", width=0.35)
    a.point((0, 0), color="ink", r=2.0)
    a.caption = "in the plane: 5 returns"
    for k in range(3):
        e = np.zeros(3)
        e[k] = 40
        b.arrow(tuple(CAM.project([0, 0, 0])), tuple(CAM.project(e)), color="muted", width=style.AXIS,
                label="xyz"[k], pos="auto")
    b.path([tuple(CAM.project(p)) for p in W3], color="accent", width=0.35)
    b.point(tuple(CAM.project([0, 0, 0])), color="ink", r=2.0)
    b.caption = "in space: no return"
