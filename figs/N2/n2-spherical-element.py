"""N2, Chapter 11, fig:cov-spherical-element.

A small spherical box: rho in [1.4, 1.9], phi in [35, 55] degrees, theta in [20, 50] degrees. Its sides are drho
along the ray from the origin, rho dphi along the meridian, and rho sin phi dtheta along the circle of latitude.

The method: the program computes the exact volume (rho1^3 - rho0^3)/3 (cos phi0 - cos phi1) dtheta and checks that
it is close to rho^2 sin phi drho dphi dtheta at the middle of the box.
"""

import math

import numpy as np

from mhb.figlib import figure

P0, P1 = 1.4, 1.9
F0, F1 = math.radians(35), math.radians(55)
T0, T1 = math.radians(20), math.radians(50)
VOL = (P1 ** 3 - P0 ** 3) / 3 * (math.cos(F0) - math.cos(F1)) * (T1 - T0)
MID = ((P0 + P1) / 2) ** 2 * math.sin((F0 + F1) / 2) * (P1 - P0) * (F1 - F0) * (T1 - T0)
assert abs(VOL - MID) < 0.02 * VOL


def S(r, f, t):
    return (r * math.sin(f) * math.cos(t), r * math.sin(f) * math.sin(t), r * math.cos(f))


FS = np.linspace(F0, F1, 12)
TS = np.linspace(T0, T1, 12)
ALT = ("Three axes x, y, z. A small solid lies between two spheres about the origin, between two cones about the "
       "z-axis, and between two half planes through the z-axis. Faint lines join its corners to the origin. Its "
       "three edges at one corner are labelled delta rho along the ray, rho delta phi along a meridian, and rho sin "
       "phi delta theta along a circle of latitude.")


@figure("n2-spherical-element", size=(3.0, 2.6), view=(30, 22), alt=ALT)
def sph_element(c):
    c.axes3((2.0, 2.0, 2.0))
    for f in (F0, F1):
        for t in (T0, T1):
            c.segment3((0, 0, 0), S(P0, f, t), color="light", width=0.4, dash="dashed")
    for r in (P0, P1):
        c.polygon3([S(r, f, T0) for f in FS] + [S(r, F1, t) for t in TS]
                   + [S(r, f, T1) for f in FS[::-1]] + [S(r, F0, t) for t in TS[::-1]], k=0.7 if r == P1 else 0.8,
                   edge="accent")
    for f in (F0, F1):
        c.polygon3([S(P0, f, t) for t in TS] + [S(P1, f, t) for t in TS[::-1]], k=0.75, edge="accent")
    for t in (T0, T1):
        c.polygon3([S(P0, f, t) for f in FS] + [S(P1, f, t) for f in FS[::-1]], k=0.65, edge="accent")
    c.label(S((P0 + P1) / 2, F1, T0), r"\Delta\rho", pos="below", size="small")
    c.label(S(P1, (F0 + F1) / 2, T0), r"\rho\,\Delta\varphi", pos="left", size="small")
    c.label(S(P1, F0, (T0 + T1) / 2), r"\rho\sin\varphi\,\Delta\theta", pos="above right", size="small")
