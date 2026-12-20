"""G5, Chapter 6, fig:shom-opening. Two closed curves on the torus.

The torus is drawn as in fig:cw-opening: an outer ellipse with semi-axes 1.1 and 0.6 and the two lips of the hole.
The curve z_1 is a small ellipse on the front of the surface, between the lower lip and the outer edge, and it is the
edge of a shaded disc. The curve z_2 is a meridian round the tube on the left: its front half is solid and its back
half dashed, and it meets the outer edge at its top and bottom. The program checks that the disc of z_1 lies on the
visible part of the surface, that the ends of z_2 lie on the outer edge, and that the Delta complex of the torus with
one vertex gives H_1 of rank 2, so z_2 can have infinite order.
"""

import numpy as np

from mhb.figlib import FULL, figure

RX, RY = 1.1, 0.6                      # outer ellipse
Z1 = (0.0, -0.40, 0.20, 0.075)          # centre and semi-axes of z_1
MX = -0.77                              # the meridian z_2 sits at x = MX
MY = RY * np.sqrt(1 - (MX / RX) ** 2)   # its half height, so its ends lie on the outer edge


def ellipse(cx, cy, rx, ry, a0=0, a1=360, n=120):
    t = np.radians(np.linspace(a0, a1, n))
    return np.stack([cx + rx * np.cos(t), cy + ry * np.sin(t)], axis=1)


# z_1 lies inside the outer ellipse and below the lower lip of the hole (which reaches down to y = -0.19).
for x, y in ellipse(*Z1):
    assert (x / RX) ** 2 + (y / RY) ** 2 < 0.95 and y < -0.19 - 0.05
# the ends of z_2 are on the outer ellipse
assert abs((MX / RX) ** 2 + (MY / RY) ** 2 - 1) < 1e-12

# H_1 of the one-vertex torus: d_1 = 0 and d_2 has the columns a + b - c twice, so H_1 has rank 3 - 1 = 2.
D2 = np.array([[1, 1], [1, 1], [-1, -1]])
assert 3 - np.linalg.matrix_rank(D2) == 2 and 2 - np.linalg.matrix_rank(D2) == 1

ALT = ("A torus, a ring shape seen from slightly above. On its front a small closed curve z one surrounds a shaded "
       "disc. On the left a second closed curve z two goes once round the tube, half of it solid in front and half "
       "dashed behind.")


@figure("g5-shom-opening", size=(FULL * 0.8, 1.9), alt=ALT)
def plot(c):
    c.path(ellipse(0, 0, RX, RY), color="ink", width=0.8, closed=True)
    c.path(ellipse(0, 0.06, 0.42, 0.17, 200, 340), color="ink", width=0.8)
    c.path(ellipse(0, -0.07, 0.34, 0.12, 25, 155), color="ink", width=0.8)
    c.region(ellipse(*Z1), color="accent", k=0.6)
    c.path(ellipse(*Z1), color="accent", width=1.2, closed=True)
    c.label((Z1[0] + Z1[2], Z1[1]), "z_1", pos="right", size="footnotesize")
    front = ellipse(MX, 0, 0.11, MY, 90, 270)
    back = ellipse(MX, 0, 0.11, MY, -90, 90)
    c.path(front, color="accent", width=1.2)
    c.path(back, color="accent", width=0.9, dash="dashed")
    c.arrow(front[58], front[62], color="accent", width=1.2)
    c.label((MX - 0.11, -0.12), "z_2", pos="left", size="footnotesize")
    c.view(-1.35, 1.35, -0.75, 0.75)
