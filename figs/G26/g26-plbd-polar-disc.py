"""G26, Chapter 10, fig:plbd-polar-disc. The polar of a disc whose centre moves.

D = B + a e_1 with 0 <= a < 1 has h_D(y) = a y_1 + |y|, so its polar is the set of y with |y| <= 1 - a y_1. This is
the ellipse with the centre (-a/(1 - a^2), 0) and the semi-axes 1/(1 - a^2) and 1/sqrt(1 - a^2). The program checks
the ellipse against the support function in many directions, and checks that it grows and moves to the left.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

AS = (0.0, 0.3, 0.6)


def ellipse(a, n=361):
    c, p, q = -a / (1 - a * a), 1 / (1 - a * a), 1 / math.sqrt(1 - a * a)
    t = np.linspace(0, 2 * math.pi, n)
    return np.column_stack([c + p * np.cos(t), q * np.sin(t)])


def disc(a, n=361):
    t = np.linspace(0, 2 * math.pi, n)
    return np.column_stack([a + np.cos(t), np.sin(t)])


th = np.linspace(0, 2 * math.pi, 3000, endpoint=False)
U = np.column_stack([np.cos(th), np.sin(th)])
prev = None
for a in AS:
    E = ellipse(a, 4001)
    # radial function of the polar is 1/h_D: the point of the polar in direction u is u / h_D(u)
    R = U / (a * U[:, 0] + 1)[:, None]
    c, p, q = -a / (1 - a * a), 1 / (1 - a * a), 1 / math.sqrt(1 - a * a)
    assert np.allclose(((R[:, 0] - c) / p) ** 2 + (R[:, 1] / q) ** 2, 1)
    # every boundary point y of the ellipse satisfies |y| = 1 - a y_1
    assert np.allclose(np.linalg.norm(E, axis=1), 1 - a * E[:, 0])
    area = math.pi * p * q
    if prev is not None:
        assert area > prev[0] and c < prev[1]
    prev = (area, c)
print("areas", [round(math.pi / (1 - a * a) ** 1.5, 4) for a in AS])

ALT = ("Three small pictures side by side. In each a unit circle drawn solid, with its centre at the distance 0, 0.3 "
       "and 0.6 to the right of the origin, and its polar, a dashed ellipse around the origin. The ellipse is a circle "
       "in the first picture and becomes larger and moves to the left in the next two.")


@figure("g26-plbd-polar-disc", size=(FULL, 1.75), panels=3, share=True, alt=ALT)
def polar_disc(*cs):
    for c, a in zip(cs, AS):
        c.view(-2.65, 1.75, -1.55, 1.45)
        c.region(disc(a, 121), color="accent")
        c.path(disc(a), color="ink", width=0.8)
        c.path(ellipse(a), color="accent", width=1.0, dash="dashed")
        c.point((0, 0), r=1.2)
        c.text((-0.45, -1.48), f"$a = {a:g}$", pos="center", size="footnotesize")
