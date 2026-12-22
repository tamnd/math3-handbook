"""C8, Chapter 7, fig:hmec-liouville. A disk of states of the pendulum at four times.

The disk with the center (0, 1.4) and the radius 0.5 is carried by q' = p, p' = -sin q (Runge-Kutta, 500 steps) to the
times 0, 1.5, 3 and 5. The program asserts that the area of the polygon stays pi/4 to 3e-4 (hmeckit.disk).
"""

import math

import numpy as np
from hmeckit import TIMES, disk, down, rotation, separatrix, swing

from mhb.figlib import figure, style

Q0, Q1 = -3.7, 3.7
ALT = ("The phase plane with thin levels of the energy. A shaded disk above the origin moves to the right and turns "
       "around the point zero. At each later time the region is longer and more bent, with four regions in all, marked "
       "with their times.")
AT = ((0.95, 1.4), (2.75, 0.95), (2.3, -1.35), (-2.05, -0.25))


def level(c, pts, **kw):
    for k in (-1, 0, 1):
        z = [(q + 2 * math.pi * k, p) for q, p in pts]
        run = [w for w in z if Q0 <= w[0] <= Q1]
        if len(run) > 1:
            c.path(run, **kw)


@figure("c8-hmec-liouville", size=(4.6, 3.3), alt=ALT)
def carried(c):
    c.axes(Q0, Q1, -2.7, 2.9, xlabel="q", ylabel="p", xticks=(), yticks=(), zero="", over=0.2)
    grey = {"color": "muted", "width": style.CONSTR}
    for E in (-0.3,):
        level(c, swing(E), **grey)
    for pts in (rotation(2.3, Q0, Q1), down(rotation(2.3, Q0, Q1))):
        c.path(pts, **grey)
    for pts in (separatrix(), down(separatrix())):
        level(c, pts, color="muted", width=style.VECTOR, dash="dashed")
    for i, t in enumerate(TIMES):
        z = [tuple(w) for w in disk(t)]
        assert max(w[0] for w in z) < Q1
        c.region(z, k=0.68, edge="accent", width=style.VECTOR)
        c.label(AT[i], f"t = {t:g}", pos="center", size="footnotesize")
