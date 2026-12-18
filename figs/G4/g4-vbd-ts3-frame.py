"""G4, Chapter 6, fig:vbd-ts3-frame.

One panel. The fibre e^{it} q of the Hopf map over a point of latitude 40 degrees of S^2, a great circle of S^3,
drawn in R^3 by the stereographic projection sigma(x) = (x1, x2, x3) / (1 - x4) from (0, 0, 0, 1). At eight points of
it, the images under the derivative of sigma of the fields X_1 = iq (blue), X_2 = jq (orange) and X_3 = kq (teal) of
@eq:vbd-s3-frame. Two more fibres are drawn thin for orientation.

The program checks that X_1, X_2, X_3 are orthonormal and orthogonal to q at each point, that X_1 is the velocity
of the fibre, and that the three image vectors in R^3 are linearly independent (their determinant is far from 0).
"""

import math

import numpy as np

from g4kit import Scene, hopf_fibre, hopf_point, sphere, stereo_s3
from mhb.figlib import FULL, figure


def frame(x):
    x1, x2, x3, x4 = x
    return [np.array([-x2, x1, -x4, x3]), np.array([-x3, x4, x1, -x2]), np.array([-x4, -x3, x2, x1])]


def sigma(x):
    return np.array(x[:3]) / (1 - x[3])


def dsigma(x, v, h=1e-6):
    return (sigma(x + h * v) - sigma(x - h * v)) / (2 * h)


Q = sphere(0.3, math.radians(40))
Z1, Z2 = hopf_point(Q)
PTS = []
for t in np.linspace(0, 2 * math.pi, 8, endpoint=False):
    w1, w2 = np.exp(1j * t) * Z1, np.exp(1j * t) * Z2
    x = np.array([w1.real, w1.imag, w2.real, w2.imag])
    F = frame(x)
    G = np.array([[u @ v for v in F] for u in F])
    assert np.allclose(G, np.eye(3)) and all(abs(u @ x) < 1e-12 for u in F)
    vel = np.array([-x[1], x[0], -x[3], x[2]])
    assert np.allclose(vel, F[0])
    img = [dsigma(x, v) for v in F]
    assert abs(np.linalg.det(np.array(img))) > 0.05
    assert np.allclose(sigma(x), stereo_s3(w1, w2))
    PTS.append((sigma(x), img))
FIB = hopf_fibre(Q, n=241)
OTHER = [hopf_fibre(sphere(u, math.radians(40)), n=241) for u in (0.3 + 2.1, 0.3 + 4.2)]
COL = ["series1", "series2", "series3"]
ALT = ("A tilted circle in space drawn as a thick curve, with two thinner circles linked with it. At eight points of "
       "the thick circle three arrows start, one blue arrow along the circle and an orange and a teal arrow pointing "
       "away from it in different directions that change from point to point.")


@figure("g4-vbd-ts3-frame", size=(FULL * 0.8, 2.6), panels=1, view=(-55, 25), alt=ALT)
def ts3(a):
    s = Scene(a)
    for f in OTHER:
        s.curve(f, color="muted", width=0.4)
    s.curve(FIB, color="ink", width=0.9)
    for p, img in PTS:
        for v, c in zip(img, COL):
            s.arrow(p, p + 0.3 * v, color=c, width=0.7)
    s.draw()
    s = Scene(a)
    for p, _ in PTS:
        s.dot(p, r=0.03)
    s.draw()
