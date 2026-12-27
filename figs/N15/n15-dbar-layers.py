"""N15, Chapter 5, fig:dbar-layers. The sets of the proof of Hoermander's theorem and the weights on them.

The program checks that the sets are nested.
"""

import numpy as np

from mhb.figlib import WIDE, figure, tint

SETS = (((0, 0), 4.0, 2.2), ((0, -0.35), 2.95, 1.45), ((0, -0.62), 1.75, 0.75))
q = np.linspace(0, 2 * np.pi, 145)
RINGS = [np.column_stack([m[0] + a * np.cos(q), m[1] + b * np.sin(q)]) for m, a, b in SETS]
for (m, a, b), inner in zip(SETS, RINGS[1:]):
    assert np.all(((inner[:, 0] - m[0]) / a) ** 2 + ((inner[:, 1] - m[1]) / b) ** 2 < 1)

ALT = ("Three ellipses, one inside the other. The smallest is Omega_a and carries the weight phi. The ring around it, up "
       "to the boundary of Omega_{a+1}, carries phi + chi(p). The outer ring, up to the boundary of Omega, carries "
       "phi + chi(p) and the note that psi is at least 0.")


@figure("n15-dbar-layers", size=(WIDE * 0.8, 2.1), alt=ALT)
def layers(c):
    c.view(-4.6, 4.9, -2.3, 2.35)
    for ring, k in zip(RINGS, (0.93, 0.83, 0.7)):
        c.path(ring[:-1], color=None, fill=tint("accent", k), closed=True, layer=1)
        c.path(ring[:-1], color="ink", width=0.9, closed=True)
    c.label((0, -0.62), r"\varphi", pos="center")
    c.label((0, 0.58), r"\varphi + \chi(p)", pos="center")
    c.label((0, 1.58), r"\varphi + \chi(p), \ \psi \ge 0", pos="center")
    for (m, a, b), s, t in zip(SETS, (r"\Omega", r"\Omega_{a+1}", r"\Omega_a"), (35, 25, 25)):
        t = np.radians(t)
        p = (m[0] + a * np.cos(t), m[1] + b * np.sin(t))
        if s == r"\Omega":
            c.label(p, s, pos="above right")
        else:
            c.label(p, s, pos="below left", size="footnotesize", gap=3)
