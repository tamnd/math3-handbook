"""G2, Chapter 6, fig:cnq-dandelin. A cone, a plane and the two Dandelin spheres.

The cone has vertex O = 0, axis the z-axis and half angle alpha = 25 degrees; the plane is n . x = 1 with
n = (sin(theta), 0, cos(theta)), theta = 35 degrees. A sphere with centre (0, 0, t) touches the cone when its radius is
t sin(alpha), along the circle at height t cos^2(alpha), and touches the plane when |t cos(theta) - 1| = t sin(alpha).
So t = 1 / (cos(theta) + sin(alpha)) for the small sphere and t = 1 / (cos(theta) - sin(alpha)) for the large one.
They touch the plane at the foci F1 and F2. The program checks |PF1| + |PF2| = |Q1 Q2| for points P of the section,
where Q1 and Q2 are the points where the generator OP meets the two circles of contact.
"""

import numpy as np

from mhb.figlib import figure, style
from mhb.figlib.space import Camera

ALPHA, THETA = np.radians(25), np.radians(35)
N = np.array([np.sin(THETA), 0, np.cos(THETA)])
VIEW = (-30, 12)
ZTOP = 3.9


def g(phi):
    return np.array([np.sin(ALPHA) * np.cos(phi), np.sin(ALPHA) * np.sin(phi), np.cos(ALPHA)])


T = [1 / (np.cos(THETA) + np.sin(ALPHA)), 1 / (np.cos(THETA) - np.sin(ALPHA))]
C = [np.array([0, 0, t]) for t in T]
R = [t * np.sin(ALPHA) for t in T]
FOCI = [c - (c @ N - 1) * N for c in C]
for c, r, f in zip(C, R, FOCI):
    assert abs(abs(c @ N - 1) - r) < 1e-12 and abs(f @ N - 1) < 1e-12


def on_plane(phi):
    return g(phi) / (g(phi) @ N)


def contact(i, phi):
    return T[i] * np.cos(ALPHA) * g(phi)


for phi in np.linspace(0, 2 * np.pi, 37):
    P = on_plane(phi)
    s = np.linalg.norm(P - FOCI[0]) + np.linalg.norm(P - FOCI[1])
    assert abs(s - np.linalg.norm(contact(1, phi) - contact(0, phi))) < 1e-12
    for i in range(2):  # Q_i is on the sphere and on the cone
        assert abs(np.linalg.norm(contact(i, phi) - C[i]) - R[i]) < 1e-12

PHI_P = np.radians(-80)
ALT = ("A cone with its vertex at the bottom, cut by a tilted plane in an ellipse. A small sphere sits inside the "
       "cone below the plane and a large sphere sits inside the cone above it. Each sphere touches the cone along "
       "a horizontal circle and touches the plane at one point, F1 and F2. A point P of the ellipse is joined to "
       "F1 and F2, and the line of the cone through P meets the two circles at Q1 and Q2.")


@figure("g2-cnq-dandelin", size=(3.0, 3.5), view=VIEW, alt=ALT)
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
    cv.polygon3([c0 + a * u + b * np.array([0, 1, 0]) for a, b in ((-1.7, -1.05), (0.9, -1.05), (0.9, 1.05), (-1.7, 1.05))],
                fill="accent", k=0.85, opacity=0.55)
    ell = [on_plane(t) + 0.003 * N for t in np.linspace(0, 2 * np.pi, 145)]
    for p, q in zip(ell, ell[1:]):
        cv.segment3(p, q, color="accent", width=style.CURVE)
    for i in range(2):
        cv.circle(cam.project(C[i]), R[i], color="ink", width=style.CONSTR)
        circ = [contact(i, t) for t in np.linspace(0, 2 * np.pi, 97)]
        cv.path(circ, color="ink", width=style.CONSTR, dash="dashed")
    P = on_plane(PHI_P)
    Q1, Q2 = contact(0, PHI_P), contact(1, PHI_P)
    cv.path([(0, 0, 0), smax * g(PHI_P)], color="ink", width=style.VECTOR)
    cv.path([P, FOCI[0]], color="ink")
    cv.path([P, FOCI[1]], color="ink")
    cv.point(FOCI[0], "F_1", pos="right")
    cv.point(FOCI[1], "F_2", pos="right")
    cv.point(P, "P", pos="left")
    cv.point(Q1, "Q_1", pos="left")
    cv.point(Q2, "Q_2", pos="below left")
    cv.point((0, 0, 0), "O", pos="below")
