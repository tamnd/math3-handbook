"""N3, Chapter 4, fig:cpt-fip.

Nested nonempty compact sets K_1, K_2, K_3, ... of the plane have a common point, with no condition on their
diameters. Here K_n is the closed region inside the ellipse with semi-axes a_n = 2 + 1/n and b_n = 0.3 + 0.6/n about
the origin. Their intersection is the ellipse region with semi-axes 2 and 0.3, drawn darker, and their diameters
2 a_n tend to 4 and not to 0.

The program checks that the semi-axes decrease, so that the regions are nested.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

AX = [(2 + 1 / n, 0.3 + 0.6 / n) for n in range(1, 6)]
assert all(a1 > a2 and b1 > b2 for (a1, b1), (a2, b2) in zip(AX, AX[1:]))
T = np.linspace(0, 2 * math.pi, 181)
ALT = ("Five nested ellipses, each inside the one before, labelled K1, K2, K3 from the outside in. They grow "
       "thinner faster than they grow shorter. Inside all of them a thin dark ellipse is shaded, the part common "
       "to all the sets, which is long and not a single point.")


@figure("n3-cpt-fip", size=(FULL, 1.75), alt=ALT)
def fip(c):
    c.view(-4.2, 4.2, -1.0, 1.0)
    for n, (a, b) in enumerate(AX):
        ring = [(a * math.cos(t), b * math.sin(t)) for t in T]
        c.region(ring, k=0.93 - 0.04 * n)
        c.path(ring, color="ink", width=0.5, closed=True)
    core = [(2 * math.cos(t), 0.3 * math.sin(t)) for t in T]
    c.region(core, k=0.45)
    c.path(core, color="accent", width=0.9, closed=True)
    c.label((2.75, 0), "K_1", pos="center", size="scriptsize")
    c.label((3.35, -0.82), "K_2", pos="right", size="scriptsize")
    c.segment((3.35, -0.8), (2.39, -0.06), color="muted", width=0.4)
    c.label((-3.35, -0.82), "K_3", pos="left", size="scriptsize")
    c.segment((-3.35, -0.8), (-2.29, -0.03), color="muted", width=0.4)
    c.label((3.4, 0.75), r"\bigcap_n K_n", pos="center", size="footnotesize", color="accent")
    c.segment((3.0, 0.62), (1.4, 0.15), color="accent", width=0.4)
