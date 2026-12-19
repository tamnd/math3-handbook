"""G2, Chapter 6, fig:cnq-dandelin. A cone, a cutting plane, one Dandelin sphere, the plane sigma and the directrix d.

The cone has apex V = 0, the z-axis as its axis and the half-angle alpha = 25 degrees. The cutting plane Pi is
n . x = 1 with n = (sin(theta), 0, cos(theta)), theta = 35 degrees, so it makes the angle beta = 90 - theta = 55
degrees with the axis. The sphere with centre (0, 0, t) touches the cone when its radius is t sin(alpha), along the
circle at height t cos^2(alpha), and it touches Pi when |t cos(theta) - 1| = t sin(alpha); the small sphere has
t = 1 / (cos(theta) + sin(alpha)). It touches Pi at the focus F. The plane sigma of the circle of contact meets Pi in
the directrix d. The program checks |PF| = |PQ| and |PF| = e dist(P, d) with e = cos(beta) / cos(alpha) for points P
of the section, where Q is the point where the line VP meets the circle of contact.
"""

import numpy as np

from mhb.figlib import figure, style
from mhb.figlib.space import Camera

ALPHA, THETA = np.radians(25), np.radians(35)
BETA = np.pi / 2 - THETA
N = np.array([np.sin(THETA), 0, np.cos(THETA)])
VIEW = (-30, 12)
ZTOP = 2.25
E = np.cos(BETA) / np.cos(ALPHA)


def g(phi):
    return np.array([np.sin(ALPHA) * np.cos(phi), np.sin(ALPHA) * np.sin(phi), np.cos(ALPHA)])


T = 1 / (np.cos(THETA) + np.sin(ALPHA))
C = np.array([0, 0, T])
R = T * np.sin(ALPHA)
F = C - (C @ N - 1) * N
Z0 = T * np.cos(ALPHA) ** 2  # the plane sigma
XD = (1 - np.cos(THETA) * Z0) / np.sin(THETA)  # d is the line x = XD, z = Z0
assert abs(abs(C @ N - 1) - R) < 1e-12 and abs(F @ N - 1) < 1e-12


def on_plane(phi):
    return g(phi) / (g(phi) @ N)


def contact(phi):
    return T * np.cos(ALPHA) * g(phi)


for phi in np.linspace(0, 2 * np.pi, 37):
    P, Q = on_plane(phi), contact(phi)
    assert abs(np.linalg.norm(Q - C) - R) < 1e-12 and abs(Q[2] - Z0) < 1e-12
    dist_d = np.hypot(P[0] - XD, P[2] - Z0)
    assert abs(np.linalg.norm(P - F) - np.linalg.norm(P - Q)) < 1e-12
    assert abs(np.linalg.norm(P - F) - E * dist_d) < 1e-12

PHI_P = np.radians(-80)
ALT = ("A cone with its apex V at the bottom, cut by a tilted plane in an ellipse. A sphere sits inside the cone "
       "below the plane. It touches the cone along a horizontal circle and touches the plane at the point F. The "
       "horizontal plane of the circle is drawn as a pale patch, and the line d where it meets the tilted plane "
       "is drawn. A point P of the ellipse is joined to F, and the line of the cone through P meets the circle "
       "at Q.")


@figure("g2-cnq-dandelin", size=(3.0, 2.9), view=VIEW, alt=ALT)
def dandelin(cv):
    cam = Camera(*VIEW)
    smax = ZTOP / np.cos(ALPHA)
    for phi in np.linspace(0, 2 * np.pi, 17)[:-1]:
        cv.segment3((0, 0, 0), smax * g(phi), color="muted", width=style.CONSTR)
    rim = [smax * g(t) for t in np.linspace(0, 2 * np.pi, 73)]
    for p, q in zip(rim, rim[1:]):
        cv.segment3(p, q, color="muted", width=style.CONSTR)
    u = np.array([np.cos(THETA), 0, -np.sin(THETA)])
    c0 = np.array([0, 0, 1 / np.cos(THETA)])
    ad = (1 / np.cos(THETA) - Z0) / np.sin(THETA)  # d is where a = ad on the patch of Pi
    cv.polygon3([c0 + a * u + b * np.array([0, 1, 0]) for a, b in ((-1.7, -1.05), (ad, -1.05), (ad, 1.05), (-1.7, 1.05))],
                fill="accent", k=0.85, opacity=0.55)
    cv.polygon3([(x, y, Z0) for x, y in ((-0.75, -1.05), (XD, -1.05), (XD, 1.05), (-0.75, 1.05))],
                fill="muted", k=0.9, opacity=0.45)
    cv.segment3((XD, -1.05, Z0), (XD, 1.05, Z0), color="ink", width=style.VECTOR)
    cv.label((XD, 1.05, Z0), "d", pos="right")
    cv.label((-0.75, -1.05, Z0), r"\sigma", pos="left")
    ell = [on_plane(t) + 0.003 * N for t in np.linspace(0, 2 * np.pi, 145)]
    for p, q in zip(ell, ell[1:]):
        cv.segment3(p, q, color="accent", width=style.CURVE)
    cv.circle(cam.project(C), R, color="ink", width=style.CONSTR)
    cv.path([contact(t) for t in np.linspace(0, 2 * np.pi, 97)], color="ink", width=style.CONSTR, dash="dashed")
    P, Q = on_plane(PHI_P), contact(PHI_P)
    cv.path([(0, 0, 0), smax * g(PHI_P)], color="ink", width=style.CONSTR)
    cv.path([P, F], color="ink")
    cv.path([P, Q], color="ink")
    cv.point(P, "P", pos="left")
    # F and Q sit among the rulings of the cone, so their labels get a halo.
    for X, name in ((F, "F"), (Q, "Q")):
        cv.point(X)
        cv.label(X, name, pos="right" if name == "F" else "left", halo=True)
    cv.point((0, 0, 0), "V", pos="below")
