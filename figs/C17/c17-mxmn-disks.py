"""C17, Chapter 5, fig:mxmn-disks. Two disks that touch at 0, and the failure of the sum rule for normal cones.

C1 is the closed unit disk about (-1, 0) and C2 the closed unit disk about (1, 0). They meet only at 0. The
normal cone of C1 at 0 is the ray of the vectors (t, 0) with t >= 0, and the normal cone of C2 at 0 is the ray
with t <= 0. Their sum is the horizontal line. The normal cone of C1 cap C2 = {0} at 0 is the plane, and it holds
the vertical vector (0, 1).
"""

import numpy as np

from mhb.figlib import FULL, figure

C1, C2 = np.array([-1.0, 0.0]), np.array([1.0, 0.0])


def in_disk(p, c):
    return float(np.dot(p - c, p - c)) <= 1.0 + 1e-12


def normal(v, c):
    # v is normal to the disk about c at 0 when <v, y - 0> <= 0 for all y in the disk (check on the rim)
    return all(float(np.dot(v, c + np.array([np.cos(s), np.sin(s)]))) <= 1e-9 for s in np.linspace(0, 2 * np.pi, 721))


assert in_disk(np.zeros(2), C1) and in_disk(np.zeros(2), C2)
assert not any(in_disk(p, C1) and in_disk(p, C2) for p in [np.array([0.0, 0.01]), np.array([0.01, 0.0])])
assert normal(np.array([1.0, 0.0]), C1) and not normal(np.array([-1.0, 0.0]), C1)
assert normal(np.array([-1.0, 0.0]), C2) and not normal(np.array([1.0, 0.0]), C2)
assert not normal(np.array([0.0, 1.0]), C1) and not normal(np.array([0.0, 1.0]), C2)

def rim(c, n=144):
    return [(c[0] + np.cos(s), c[1] + np.sin(s)) for s in np.linspace(0, 2 * np.pi, n, endpoint=False)]


ALT = ("Two shaded unit disks, labelled C_1 on the left and C_2 on the right, touch at the origin. From the origin "
       "an arrow points right, labelled N of C_1 at 0, and an arrow points left, labelled N of C_2 at 0. A dashed "
       "arrow points straight up from the origin, labelled (0, 1).")


@figure("c17-mxmn-disks", size=(FULL, 2.3), alt=ALT)
def disks(c):
    c.view(-2.2, 2.2, -1.2, 1.7)
    c.region(rim(C1), color="series1", edge="series1")
    c.region(rim(C2), color="series2", edge="series2")
    c.arrow((0, 0), (1.5, 0), color="ink", width=1.2)
    c.arrow((0, 0), (-1.5, 0), color="ink", width=1.2)
    c.label((1.0, 0), r"N_{C_1}(0)", pos="above", gap=4)
    c.label((-1.0, 0), r"N_{C_2}(0)", pos="above", gap=4)
    c.arrow((0, 0), (0, 1.4), color="ink", dash="dashed", width=1.0)
    c.label((0, 1.4), r"(0, 1)", pos="right", gap=3)
    c.point((0, 0), r=1.6)
    c.label((-1.0, -0.55), "C_1", pos="center", halo=True)
    c.label((1.0, -0.55), "C_2", pos="center", halo=True)
