"""G2, Chapter 2, fig:ipl-glide. Footprints along the axis of a glide reflection.

The axis l is the x-axis and g(x, y) = (x + 0.6, -y), the glide reflection with vector (0.6, 0). The first footprint
F_0 lies above the axis, and F_k = g^k(F_0). The program checks that g^2 is the translation by (1.2, 0) on each
footprint and that g has no fixed point.
"""

import numpy as np

from mhb.figlib import figure

FOOT = np.array([[-0.25, 0.0], [-0.2, 0.06], [-0.05, 0.07], [0.12, 0.1], [0.23, 0.08], [0.27, 0.0], [0.21, -0.06],
                 [0.05, -0.06], [-0.1, -0.045], [-0.21, -0.05]]) + np.array([0.0, 0.2])
V = np.array([0.6, 0.0])
TOES = [((0.33, 0.16), 0.035), ((0.335, 0.225), 0.026), ((0.31, 0.275), 0.022), ((0.27, 0.31), 0.018)]


def g(P):
    return np.array([[x + V[0], -y] for x, y in P])


FEET = [FOOT]
for _ in range(5):
    FEET.append(g(FEET[-1]))
TOE_SETS = [TOES]
for _ in range(5):
    TOE_SETS.append([((x + V[0], -y), r) for (x, y), r in TOE_SETS[-1]])
for k in range(4):
    assert np.allclose(FEET[k + 2], FEET[k] + 2 * V)
# g(x) = x would need y = -y and x = x + 0.6
assert V[0] != 0

ALT = ("Six footprints along a horizontal dashed line l, alternately above and below it, each a mirror image of the "
       "one before, moved to the right. A coloured arrow g goes from the first footprint to the second, and a "
       "longer arrow g squared from the first to the third.")


@figure("g2-ipl-glide", size=(4.4, 1.25), alt=ALT)
def glide(c):
    c.segment((-0.45, 0), (3.5, 0), color="ink", dash="dashed")
    c.label((3.5, 0), r"\ell", pos="right")
    for k, F in enumerate(FEET):
        c.region(F, color="accent" if k == 0 else "muted")
        c.polygon(F, color="accent" if k == 0 else "muted")
        for p, r in TOE_SETS[k]:
            c.circle(p, r, color="accent" if k == 0 else "muted")
    c0 = FEET[0].mean(axis=0)
    c.arrow(c0 + np.array([0.18, -0.08]), FEET[1].mean(axis=0) + np.array([-0.18, 0.06]), color="accent", width=0.7)
    c.label((c0 + FEET[1].mean(axis=0)) / 2, "g", pos="below left", color="accent")
    c.path([c0 + np.array([0, 0.12]), c0 + np.array([0.6, 0.3]), c0 + np.array([1.2, 0.12])], smooth=True,
           arrow="->", width=0.7)
    c.label(c0 + np.array([0.6, 0.3]), "g^2", pos="above")
