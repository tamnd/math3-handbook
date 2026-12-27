"""G16, Chapter 11, fig:hofr-derivative. Rescaled images converge to the derivative, and a map near A on an ellipse.

For phi(q, p) = (q + p^2, p) and x0 = (0, 1/2) the rescaled map is z -> (z_q + z_p + lam z_p^2, z_p), and the
derivative is A = [[1, 1], [0, 1]]. The program asserts that the rescaled image of the unit circle is within lam of
the image under A. In (b) chi(z) = A(0.9 z + 0.03 (sin 2p, sin 3q)); the program asserts that chi has a positive
Jacobian on the closed ellipse and that chi(boundary of E) lies strictly between the boundaries of A(E) and A(0.8 E).
"""

import math

import numpy as np

from mhb.figlib import figure

A = np.array([[1.0, 1.0], [0.0, 1.0]])
t = np.linspace(0, 2 * math.pi, 361)
circ = np.stack([np.cos(t), np.sin(t)], axis=-1)
phi = lambda z: np.stack([z[:, 0] + z[:, 1] ** 2, z[:, 1]], axis=-1)
X0 = np.array([0.0, 0.5])
rescaled = lambda lam: (phi(X0 + lam * circ) - phi(X0[None, :])) / lam
LAMS = (1.0, 0.5, 0.125)
for lam in LAMS:
    gap = np.linalg.norm(rescaled(lam) - circ @ A.T, axis=1).max()
    assert gap <= lam + 1e-12 and math.isclose(gap, lam, rel_tol=1e-3)

AX, AY, DELTA = 1.3, 0.8, 0.2
ell = np.stack([AX * np.cos(t), AY * np.sin(t)], axis=-1)
inner = lambda z: 0.9 * z + 0.03 * np.stack([np.sin(2 * z[:, 1]), np.sin(3 * z[:, 0])], axis=-1)
chi = lambda z: inner(z) @ A.T
enorm = lambda z: np.hypot(z[:, 0] / AX, z[:, 1] / AY)
assert np.all(enorm(inner(ell)) < 1) and np.all(enorm(inner(ell)) > 1 - DELTA)
g = np.linspace(-1, 1, 81)
for x in g:
    for y in g:
        if (x * x + y * y) <= 1:
            q, p = AX * x, AY * y
            J = np.array([[0.9, 0.06 * math.cos(2 * p)], [0.09 * math.cos(3 * q), 0.9]])
            assert np.linalg.det(A @ J) > 0.7

ALT = ("Two panels. In the first, a solid blue slanted ellipse, the image of the circle under A, and three dashed "
       "closed curves around it. The dashed curve for lambda = 1 is pushed far to one side, and the curves for one "
       "half and one eighth come closer and closer to the solid ellipse. In the second, two dashed slanted ellipses, "
       "one inside the other, and between them a solid orange closed curve with small waves.")


@figure("g16-hofr-derivative", size=(5.0, 2.4), panels=2, share=False, alt=ALT)
def draw(a, b):
    for lam in LAMS:
        a.path(rescaled(lam), color="muted", width=0.9, dash="dashed")
    a.path(circ @ A.T, color="series1", width=1.3)
    a.view(-2.0, 2.6, -1.3, 1.3)
    b.path(ell @ A.T, color="muted", width=0.9, dash="dashed")
    b.path((1 - DELTA) * ell @ A.T, color="muted", width=0.9, dash="dashed")
    b.path(chi(ell), color="series2", width=1.3)
    b.view(-2.2, 2.2, -1.0, 1.0)
