"""C17, Chapter 11, fig:scbr-centre. The analytic centre of the polygon of the volume with two ellipses.

Newton's method gives the centre x_c of the 5-barrier of the polygon of the volume. The program checks that the
gradient vanishes there, that W(x_c) lies inside the polygon, that the polygon lies inside W(x_c, 5 + 2 sqrt 5), and
that the largest local distance of a vertex from x_c is 3.15 after rounding, as the text says.
"""

import math

import numpy as np

from _scbr import VOLUME, VOLUME_VERTICES

from mhb.figlib import figure

NU = 5
XC = VOLUME.newton((1, 1), 8)[-1][0]
assert np.linalg.norm(VOLUME.grad_hess(XC)[0]) < 1e-12
assert np.allclose(XC, (0.8333, 0.7143), atol=1e-4)
for q in VOLUME.ellipse(XC, 1.0, 400):
    assert VOLUME.inside(q)
R = NU + 2 * math.sqrt(NU)
DIST = [VOLUME.local(XC, v) for v in VOLUME_VERTICES]
assert max(DIST) < R and round(max(DIST), 2) == 3.15, DIST

ALT = ("A quadrilateral with corners (0, 0), (3, 0), (3, 1) and (0, 2), shaded, with a dot at its analytic centre "
       "near (0.83, 0.71). A small tinted ellipse around the centre lies inside the quadrilateral. A large dashed "
       "ellipse around the same centre, with the same shape and about 9.5 times larger, contains the quadrilateral "
       "with much room to spare.")


@figure("c17-scbr-centre", size=(3.3, 2.6), alt=ALT)
def centre(a):
    big = VOLUME.ellipse(XC, R)
    a.polygon(big, fill=None, color="ink", width=0.8, dash="dashed")
    a.region(VOLUME_VERTICES, color="muted", edge="ink")
    a.region(VOLUME.ellipse(XC), color="accent")
    a.polygon(VOLUME.ellipse(XC), fill=None, color="accent", width=1.2)
    a.point(XC, color="accent")
    a.label(XC, "x_\\phi", pos="above right", gap=3, size="small", halo=True)
    top = big[np.argmax(big[:, 1])]
    a.label(top, r"W(x_\phi, \nu + 2\sqrt\nu)", pos="above", gap=3, size="small")
