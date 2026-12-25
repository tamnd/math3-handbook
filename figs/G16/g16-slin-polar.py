"""G16, Chapter 1, fig:slin-polar. The group Sp(2) as an open solid torus, and the polar form of a shear.

(a) The torus of the radii 1 and 0.36, seen from 48 degrees above. The program computes its outline, the points where
the normal is orthogonal to the direction of view. The place in a cross section stands for log S, so the retraction
P (P^T P)^{-t/2} moves a point straight to the core. (b) The shear (q + p, p) and its factors U and S. The program
asserts P = US to 1e-12, that U is a rotation, and that the retraction keeps the unitary part.
"""

import math

import numpy as np

from mhb.figlib import figure, style

P = np.array([[1.0, 1.0], [0.0, 1.0]])
w, v = np.linalg.eigh(P.T @ P)
S = v @ np.diag(np.sqrt(w)) @ v.T
U = P @ np.linalg.inv(S)
assert np.max(abs(U - np.array([[2, 1], [-1, 2]]) / math.sqrt(5))) < 1e-12
for t in (0.25, 0.5, 0.75):
    Q = P @ v @ np.diag(w ** (-t / 2)) @ v.T
    m, x = np.linalg.eigh(Q.T @ Q)
    assert np.max(abs(Q @ x @ np.diag(m ** -0.5) @ x.T - U)) < 1e-12 and abs(np.linalg.det(Q) - 1) < 1e-12

R, r, EL = 1.0, 0.36, math.radians(48)


def flat(x, y, z):
    """The picture of a point of space: the camera is in the direction (0, -cos EL, sin EL)."""
    return x, y * math.sin(EL) + z * math.cos(EL)


def torus(phi, theta, rho=r):
    d = R + rho * np.cos(theta)
    return flat(d * np.cos(phi), d * np.sin(phi), rho * np.sin(theta))


PHI = np.linspace(0, 2 * math.pi, 241)
THETA = np.arctan2(np.sin(PHI) * math.cos(EL), math.sin(EL))
n = np.array([np.cos(PHI) * np.cos(THETA), np.sin(PHI) * np.cos(THETA), np.sin(THETA)])
assert np.max(abs(-n[1] * math.cos(EL) + n[2] * math.sin(EL))) < 1e-12   # the normal is orthogonal to the view

ALT = ("Two panels. The first is a dashed ring with a colored circle in its middle, a shaded cross section, and an "
       "arrow in it from a point P to a point U on the circle. The second has a dashed unit circle, a tilted ellipse, "
       "two orthogonal arrows of length 1 and two arrows to the ellipse.")


@figure("g16-slin-polar", size=(5.1, 2.1), panels=2, share=False, ratios=(1.3, 1), alt=ALT)
def polar(a, b):
    out = np.array(torus(PHI, THETA)).T
    hole = np.array(torus(PHI, THETA + math.pi)).T
    a.region(out, color="ink", k=0.94)
    a.path(hole, color=None, closed=True, fill="white", layer=1)
    for p in (out, hole):
        a.path(p, color="ink", width=style.VECTOR, dash="dashed", closed=True)
    a.curve(np.array(torus(PHI, 0 * PHI, 0.0)).T, color="series1", closed=True)
    phi0 = math.radians(-38)
    a.path(np.array(torus(phi0 + 0 * PHI, PHI)).T, color="ink", width=style.AXIS, closed=True, fill="series1!18!white")
    u = np.array(torus(phi0, 0.0, 0.0))
    p = np.array(torus(phi0, math.radians(75), 0.27))
    a.arrow(p, u + 0.12 * (p - u), color="ink")
    a.point(p, "P", pos="above", halo=False)
    a.point(u, "U", pos="below left", color="series1")
    a.label(torus(math.radians(150), 0.0, 0.0), "U(1)", pos="center", color="series1", halo=True)
    T = np.linspace(0, 2 * math.pi, 181)
    b.view(-1.75, 1.95, -1.3, 1.5)
    b.axes(-1.7, 1.7, -1.2, 1.2, xlabel="q", ylabel="p", xticks=(), yticks=(), over=0.15, zero="")
    b.circle((0, 0), 1, color="ink", dash="dashed", width=0.8)
    b.curve((P @ np.array([np.cos(T), np.sin(T)])).T, color="series1", closed=True)
    b.arrow((0, 0), U[:, 0], color="series2", label="Ue_1", pos="below right")
    b.arrow((0, 0), U[:, 1], color="series2", label="Ue_2", pos="above")
    b.arrow((0, 0), P[:, 0], color="series1", label="Pe_1", pos="above right")
    b.arrow((0, 0), P[:, 1], color="series1", label="Pe_2", pos="right")
