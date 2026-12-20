"""G5, Chapter 5, fig:cw-sphere-cells. Two cell structures on the sphere.

(a) The disc D^2 with its boundary circle drawn in the accent colour; the circle goes to one point v. (b) The sphere
with one 0-cell v at the south pole and one 2-cell, the rest. (c) The sphere with two 0-cells on the equator, the two
half circles of the equator as 1-cells (the back one dashed), and the two hemispheres as 2-cells. The program checks
that both alternating counts are 2.
"""

import numpy as np

from mhb.figlib import FULL, figure

CELLS_B = (1, 0, 1)
CELLS_C = (2, 2, 2)
for n in (CELLS_B, CELLS_C):
    assert n[0] - n[1] + n[2] == 2

ALT = ("Three pictures. A disc whose boundary circle is marked, with the note that the circle goes to one point v. A "
       "sphere with one point v at the bottom. A sphere with two points on the equator, which cut the equator into a "
       "front half and a back half, and the upper and lower hemispheres marked as cells.")


def ell(c, cx, cy, rx, ry, a0, a1, **kw):
    t = np.radians(np.linspace(a0, a1, 120))
    c.path(np.stack([cx + rx * np.cos(t), cy + ry * np.sin(t)], axis=1), **kw)


@figure("g5-cw-sphere-cells", size=(FULL * 0.95, 1.55), panels=3, alt=ALT)
def plot(a, b, c):
    t = np.linspace(0, 2 * np.pi, 145)[:-1]
    a.region(np.stack([np.cos(t), np.sin(t)], axis=1), color="accent")
    a.circle((0, 0), 1.0, color="accent", width=1.4)
    a.label((0, 0), "D^2", pos="center", size="footnotesize")
    a.label((0.71, 0.71), r"\partial D^2", pos=45, size="footnotesize")
    a.label((0, -1.0), r"\partial D^2 \mapsto v", pos="below", size="footnotesize")

    for cv in (b, c):
        cv.region(np.stack([np.cos(t), np.sin(t)], axis=1), color="accent", k=0.92)
        cv.circle((0, 0), 1.0, color="ink", width=0.8)
    ell(b, 0, 0, 1.0, 0.3, 180, 360, color="muted", width=0.5)
    ell(b, 0, 0, 1.0, 0.3, 0, 180, color="muted", width=0.5, dash="dashed")
    b.point((0, -1.0), "v", pos="below", r=2.4, color="accent", lcolor="ink", size="footnotesize")
    b.label((0, 0.5), "e^2", pos="center", size="footnotesize")

    ell(c, 0, 0, 1.0, 0.3, 180, 360, color="accent", width=1.3)
    ell(c, 0, 0, 1.0, 0.3, 0, 180, color="accent", width=1.0, dash="dashed")
    c.point((-1.0, 0), r=2.4, color="accent")
    c.point((1.0, 0), r=2.4, color="accent")
    c.label((0.4, -0.275), "e^1_1", pos="below", size="footnotesize")
    c.label((0.4, 0.275), "e^1_2", pos="above", size="footnotesize")
    c.label((-0.35, 0.6), "e^2_+", pos="center", size="footnotesize")
    c.label((-0.35, -0.62), "e^2_-", pos="center", size="footnotesize")
