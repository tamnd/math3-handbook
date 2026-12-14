"""A1, Chapter 11, fig:orbit-fit. A conic fitted by least squares to simulated observations of a planet on a part of
its orbit.

The method: the true orbit is the ellipse r = 2 / (1 + 0.25 cos theta) with the sun at the origin, a focus. The program
places 15 observations at equal steps of theta over an arc of 150 degrees and moves each coordinate by noise from a
normal law with standard deviation 0.01 (a fixed seed). These are simulated data, not historical ones. It fits the
conic a x^2 + b xy + c y^2 + d x + e y = 1 by least squares (numpy.linalg.lstsq) and draws it by solving, in each
direction from the origin, the quadratic equation for the distance. It checks that the fitted conic is an ellipse
(b^2 - 4ac < 0), that it stays within 0.02 of the true orbit on the observed arc, and that it is farther off on the
other side, by more than 0.05 but less than 0.5.
"""

import math

import numpy as np

from mhb.figlib import WIDE, figure

ECC, SEMI = 0.25, 2.0
RNG = np.random.default_rng(1)
N, ARC0, ARC = 15, -30.0, 150.0
TH = np.radians(np.linspace(ARC0, ARC0 + ARC, N))
R0 = SEMI / (1 + ECC * np.cos(TH))
OBS = np.column_stack([R0 * np.cos(TH), R0 * np.sin(TH)]) + 0.01 * RNG.standard_normal((N, 2))
X, Y = OBS[:, 0], OBS[:, 1]
M = np.column_stack([X * X, X * Y, Y * Y, X, Y])
CA, CB, CC, CD, CE = np.linalg.lstsq(M, np.ones(N), rcond=None)[0]
assert CB ** 2 - 4 * CA * CC < 0


def fitted_r(phi):
    co, si = math.cos(phi), math.sin(phi)
    q = CA * co * co + CB * co * si + CC * si * si
    lin = CD * co + CE * si
    return (-lin + math.sqrt(lin * lin + 4 * q)) / (2 * q)


def true_r(phi):
    return SEMI / (1 + ECC * math.cos(phi))


PHI = np.linspace(0, 2 * math.pi, 361)
DEV = np.array([abs(fitted_r(p) - true_r(p)) for p in PHI])
ON = np.array([(math.degrees(p) - ARC0) % 360 <= ARC for p in PHI])
assert DEV[ON].max() < 0.02 and 0.05 < DEV.max() < 0.5
ALT = ("An ellipse drawn dashed, the true orbit, with the sun at a focus at the origin. Fifteen dots lie along the "
       "right and upper part of it, the observations. A solid ellipse fitted to the dots follows the true orbit "
       "closely where the dots are and drifts a little away from it on the far side, where there are no dots.")


@figure("a1-orbit-fit", size=(WIDE, 2.6), alt=ALT)
def orbit(c):
    c.curve([(true_r(p) * math.cos(p), true_r(p) * math.sin(p)) for p in PHI], color="muted", width=0.6,
            dash="dashed")
    c.curve([(fitted_r(p) * math.cos(p), fitted_r(p) * math.sin(p)) for p in PHI])
    for p in OBS:
        c.point(p, r=1.4)
    c.point((0, 0))
    c.text((0, 0), "sun", pos="below", size="footnotesize")
    c.text((true_r(0) + 0.15, -0.6), "observations", pos="right", size="footnotesize")
