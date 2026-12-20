"""N7, Chapter 3, fig:bop-matrix-norm. The unit circle and its image under the shear with rows (1, 1) and (0, 1).

The image is an ellipse. Its half-axes are the singular values phi = (1 + sqrt 5)/2 and 1/phi. The long half-axis
points along the eigenvector (1, 1/phi) of A A^T, and it is the image A v of the unit vector v = (1/phi, 1)/|.|,
the eigenvector of A^T A for phi^2. The program checks these facts and the largest distance from 0 on the image of
the circle.
"""

import math

from mhb.figlib import figure

PHI = (1 + math.sqrt(5)) / 2


def a(p):
    return (p[0] + p[1], p[1])


CIRCLE = [(math.cos(2 * math.pi * i / 720), math.sin(2 * math.pi * i / 720)) for i in range(720)]
IMAGE = [a(p) for p in CIRCLE]
assert abs(max(math.hypot(*q) for q in IMAGE) - PHI) < 1e-4
assert abs(min(math.hypot(*q) for q in IMAGE) - 1 / PHI) < 1e-4
r = math.hypot(1 / PHI, 1)
V = (1 / PHI / r, 1 / r)
TIP = a(V)
assert abs(math.hypot(*TIP) - PHI) < 1e-12
assert abs(TIP[1] / TIP[0] - 1 / PHI) < 1e-12              # along the eigenvector (1, 1/phi) of A A^T

ALT = ("The unit circle about the origin, and the ellipse into which the shear maps it. The ellipse is tilted, with "
       "its long axis along a line of slope about 0.62 through the origin. An arrow from the origin to the end of the "
       "long half-axis is marked with the norm of A. A dot on the circle marks the unit vector v that the shear maps to the tip of "
       "the arrow.")


@figure("n7-bop-matrix-norm", size=(2.9, 2.4), aspect="equal", alt=ALT)
def matrix_norm(c):
    c.view(-1.9, 1.9, -1.35, 1.35)
    c.line((-1.9, 0), (1.9, 0), color="light", width=0.4)
    c.line((0, -1.35), (0, 1.35), color="light", width=0.4)
    c.circle((0, 0), 1, color="muted", width=0.8)
    c.path(IMAGE, color="accent", width=1.1, closed=True)
    c.arrow((0, 0), TIP, color="accent", width=1.0)
    c.label((0.42 * TIP[0], 0.42 * TIP[1]), r"\lVert A \rVert", pos="below right", size="footnotesize", color="accent", gap=2)
    c.point(V, r=1.6)
    c.label(V, "v", pos="below", size="footnotesize", gap=5)
    c.label((TIP[0], TIP[1]), "Av", pos="above right", size="footnotesize", color="accent", gap=2)
