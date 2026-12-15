"""N2, Chapter 5, fig:chain-spherical-coordinates.

Spherical coordinates (rho, phi, theta) of a point p: the distance rho to the origin, the angle phi from the z-axis,
and the polar angle theta of the shadow of p in the (x, y) plane. The shadow has length rho sin phi and the height
of p is rho cos phi.

The method: the program builds p from rho = 2, phi = 40 degrees, theta = 50 degrees and checks the length of the
shadow and the height, and that the angle between p and e3 is phi.
"""

import math

import numpy as np

from mhb.figlib import figure

RHO, PHI, TH = 2.0, math.radians(40), math.radians(50)
P = RHO * np.array([math.sin(PHI) * math.cos(TH), math.sin(PHI) * math.sin(TH), math.cos(PHI)])
S = np.array([P[0], P[1], 0.0])
assert abs(np.linalg.norm(S) - RHO * math.sin(PHI)) < 1e-12 and abs(P[2] - RHO * math.cos(PHI)) < 1e-12
assert abs(math.acos(P[2] / np.linalg.norm(P)) - PHI) < 1e-12
ALT = ("Three axes x, y, z. A segment of length rho goes from the origin to a point p. An arc between the z-axis "
       "and this segment marks the angle phi. A dashed vertical segment goes from p down to its shadow in the x, y "
       "plane, and a segment from the origin to the shadow, labelled rho sin phi, makes the angle theta with the "
       "x-axis, marked by a small arc.")


@figure("n2-spherical-coordinates", size=(3.0, 2.6), view=(30, 22), alt=ALT)
def spherical(c):
    c.axes3((2.0, 2.0, 2.3))
    c.segment3((0, 0, 0), P, color="accent", width=1.1)
    c.label(0.6 * P, r"\rho", pos="below right", color="accent")
    c.segment3(S, P, color="muted", width=0.6, dash="dashed")
    c.segment3((0, 0, 0), S, color="muted", width=0.7)
    c.label(S, r"\rho\sin\varphi", pos="below right", color="muted", size="footnotesize")
    a = np.linspace(0, PHI, 20)
    c.path([0.6 * np.array([math.sin(t) * math.cos(TH), math.sin(t) * math.sin(TH), math.cos(t)]) for t in a],
           color="accent", width=0.7)
    c.label(0.85 * np.array([math.sin(PHI / 2) * math.cos(TH), math.sin(PHI / 2) * math.sin(TH), math.cos(PHI / 2)]),
            r"\varphi", pos="center", color="accent")
    b = np.linspace(0, TH, 20)
    c.path([(0.5 * math.cos(t), 0.5 * math.sin(t), 0) for t in b], color="ink", width=0.7)
    c.label((0.5 * math.cos(TH / 2), 0.5 * math.sin(TH / 2), 0), r"\theta", pos="below")
    c.point(S, color="muted")
    c.point(P, r"\mathbf{p}", pos="above right")
