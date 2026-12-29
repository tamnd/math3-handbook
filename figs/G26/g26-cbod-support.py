"""G26, Chapter 2, fig:cbod-support. A body, a direction u and the two supporting lines orthogonal to u.

The body K is an ellipse with centre C, half axes A and B, turned by the angle PHI. For the unit vector u at the
angle T the program finds h_K(u) and h_K(-u) as maxima over many boundary points and checks them against the
formula h_K(u) = <C, u> + (A^2 <u, e>^2 + B^2 <u, f>^2)^(1/2), where e and f are the turned axes.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

C = np.array([0.35, 0.1])
A, B, PHI = 1.25, 0.75, math.radians(25)
E = np.array([math.cos(PHI), math.sin(PHI)])
F = np.array([-math.sin(PHI), math.cos(PHI)])
T = math.radians(65)
U = np.array([math.cos(T), math.sin(T)])
V = np.array([-U[1], U[0]])

s = np.linspace(0, 2 * math.pi, 2000, endpoint=False)
BD = C + np.outer(A * np.cos(s), E) + np.outer(B * np.sin(s), F)


def h(u):
    return float(np.max(BD @ u))


def h_exact(u):
    return float(C @ u + math.sqrt(A**2 * (u @ E) ** 2 + B**2 * (u @ F) ** 2))


HU, HM = h(U), h(-U)
assert abs(HU - h_exact(U)) < 1e-5 and abs(HM - h_exact(-U)) < 1e-5
assert HU > 0 and HM > 0                      # the origin lies inside K
X = BD[np.argmax(BD @ U)]                     # the point of contact F(K, u)
Y = BD[np.argmax(BD @ -U)]
WIDTH = HU + HM

ALT = ("An oval convex body K with the origin inside it. An arrow u points up and to the right. Two parallel lines "
       "orthogonal to u touch K, one on each side. The upper line touches K at the point F(K, u) and has the "
       "distance h_K(u) from the origin. A double arrow between the two lines shows the width w_K(u).")


@figure("g26-cbod-support", size=(FULL, 2.7), alt=ALT)
def support(c):
    c.region(BD, color="accent", edge="accent")
    L = 1.9
    for p in (HU * U, -HM * U):
        c.segment(p - L * V, p + L * V, color="ink", width=0.6)
    o = np.zeros(2)
    c.point(o, "0", pos="below left")
    c.segment(o, HU * U, color="muted", dash="dashed", width=0.6)
    c.right_angle(HU * U, HU * U + V, o)
    c.arrow(o, 0.55 * U, label="u", pos="right")
    c.label(0.78 * HU * U + 0.08 * V, "h_K(u)", pos="left")
    c.point(X, "F(K,u)", pos="above right")
    c.point(Y)
    q = 1.45 * V
    c.arrow(q - HM * U, q + HU * U, both=True, width=0.6)
    c.label(q + 0.25 * (HU - HM) * U, "w_K(u)", pos="right")
    c.label(C - 0.25 * E - 0.2 * F, "K", pos="center")
