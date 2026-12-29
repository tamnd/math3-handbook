"""G24, Chapter 10, fig:ivc-opening: a closed chain of six circles between two circles that are not concentric.

The program starts from the concentric picture with the radii 3 and 1, where six circles of radius 1 with their
centres on the circle of radius 2 close up, and inverts it at the point (6, 0) with k^2 = 27. The image of a circle
with the centre P and the radius rho is the circle with the centre O + (k^2/p)(P - O) and the radius k^2 rho/|p|,
with p the power of O. The program asserts that the outer circle is its own image, that the image of the inner circle
lies inside it with another centre, that each image of a chain circle touches the outer circle from inside, the
inner circle from outside and its two neighbours from outside, and that the six images are different.
"""

import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from g24kit import dist, pt  # noqa: E402

from mhb.figlib import figure  # noqa: E402

O, K2 = pt(6.0, 0.0), 27.0


def invert_circle(P, rho):
    p = dist(O, P) ** 2 - rho**2
    assert p > 0
    return O + (K2 / p) * (P - O), K2 * rho / p


OUTER = invert_circle(pt(0, 0), 3.0)
INNER = invert_circle(pt(0, 0), 1.0)
CHAIN = [invert_circle(2.0 * pt(np.cos(t), np.sin(t)), 1.0) for t in np.radians(20.0 + 60.0 * np.arange(6))]
assert np.allclose(OUTER[0], pt(0, 0)) and np.isclose(OUTER[1], 3.0)
assert dist(OUTER[0], INNER[0]) + INNER[1] < OUTER[1] and dist(OUTER[0], INNER[0]) > 0.5
for i, (C, r) in enumerate(CHAIN):
    assert np.isclose(dist(C, OUTER[0]), OUTER[1] - r)
    assert np.isclose(dist(C, INNER[0]), INNER[1] + r)
    D, s = CHAIN[(i + 1) % 6]
    assert np.isclose(dist(C, D), r + s) and dist(C, D) > 1e-3

ALT = ("A large circle with a smaller circle inside it, shifted to the right of the centre. Six circles of different "
       "sizes fill the ring between them: each touches the large circle from inside, the small circle from outside, "
       "and its two neighbours. The circles on the left are large and the circles on the right are small.")


@figure("g24-ivc-opening", size=(2.8, 2.8), alt=ALT)
def opening(cv):
    cv.circle(OUTER[0], OUTER[1], color="ink", width=1.0)
    cv.circle(INNER[0], INNER[1], color="ink", width=1.0)
    for j, (C, r) in enumerate(CHAIN):
        cv.circle(C, r, color="accent", width=0.8)
    cv.label(INNER[0], "\\omega_2", pos="center")
    cv.label(OUTER[0] + 3.3 * pt(np.cos(np.radians(-45)), np.sin(np.radians(-45))), "\\omega_1", pos="center")
    cv.label(CHAIN[0][0], "\\gamma_1", pos="center")
