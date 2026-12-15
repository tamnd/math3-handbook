"""N2, Chapter 14, fig:surf-sphere-parametrization.

The sphere of radius a = 1 in spherical coordinates. The point r(phi, theta) with phi = 50 degrees and
theta = 75 degrees, the radius from the origin to it, the angle phi from the positive z-axis and the angle theta from
the positive x-axis in the xy-plane. Through the point run the circle of latitude (phi constant) and the meridian
(theta constant). The equator is drawn faint.

The method: the camera is orthographic, so the outline of the sphere is the circle of radius a about the image of the
origin. The program draws each circle on the sphere in two parts: solid where the sphere faces the eye and dashed
behind it. It checks that the point lies on the sphere and on both circles, and that the point faces the eye.
"""

import math

import numpy as np

from mhb.figlib import figure

A = 1.0
PHI, THETA = math.radians(50), math.radians(75)
VIEW = (20, 20)


def r(p, t):
    return A * np.array([math.sin(p) * math.cos(t), math.sin(p) * math.sin(t), math.cos(p)])


P = r(PHI, THETA)
S = np.array([P[0], P[1], 0.0])
assert abs(np.linalg.norm(P) - A) < 1e-12
assert abs(math.acos(P[2] / A) - PHI) < 1e-12 and abs(math.atan2(P[1], P[0]) - THETA) < 1e-12
ALT = ("A sphere drawn by its outline, with three axes x, y, z from its centre. A segment of length a goes from the "
       "centre to a marked point on the sphere. An arc between the z-axis and this segment marks the angle phi, and "
       "an arc in the x, y plane from the x-axis marks the angle theta. A horizontal circle of latitude and a "
       "vertical half circle, the meridian, pass through the marked point; their hidden parts are dashed.")


def draw_on_sphere(c, pts, eye, **kw):
    """Draw a curve on the sphere: solid where the sphere faces the eye, dashed behind."""
    front = [float(p @ eye) >= 0 for p in pts]
    run = [pts[0]]
    for i in range(1, len(pts)):
        if front[i] == front[i - 1]:
            run.append(pts[i])
        else:
            run.append(pts[i])
            c.path(run, dash="solid" if front[i - 1] else "dashed", **kw)
            run = [pts[i]]
    c.path(run, dash="solid" if front[-1] else "dashed", **kw)


@figure("n2-sphere-parametrization", size=(3.0, 2.9), view=VIEW, alt=ALT)
def sphere(c):
    cam = c.camera
    assert P @ cam.eye > 0
    c.circle((0, 0), A, color="muted", width=0.6)
    s = np.linspace(0, 2 * math.pi, 121)
    draw_on_sphere(c, [r(math.pi / 2, t) for t in s], cam.eye, color="light", width=0.5)
    lat = [r(PHI, t) for t in s]
    mer = [r(p, THETA) for p in np.linspace(0, math.pi, 61)]
    assert all(abs(q[2] - P[2]) < 1e-12 for q in lat)
    assert all(abs(q[0] * math.sin(THETA) - q[1] * math.cos(THETA)) < 1e-12 for q in mer)
    draw_on_sphere(c, lat, cam.eye, color="accent", width=0.8)
    draw_on_sphere(c, mer, cam.eye, color="accent", width=0.8)
    c.arrow3((0, 0, 0), (1.55, 0, 0), color="muted", width=0.5, label="x", pos="below left")
    c.arrow3((0, 0, 0), (0, 1.5, 0), color="muted", width=0.5, label="y", pos="right")
    c.arrow3((0, 0, 0), (0, 0, 1.45), color="muted", width=0.5, label="z", pos="above")
    c.segment3((0, 0, 0), P, color="ink", width=0.9)
    c.label(0.6 * P, "a", pos="below right")
    c.segment3((0, 0, 0), S, color="muted", width=0.5, dash="dashed")
    c.segment3(S, P, color="muted", width=0.5, dash="dashed")
    a = np.linspace(0, PHI, 20)
    c.path([0.35 * r(t, THETA) for t in a], color="ink", width=0.6)
    c.label(0.22 * r(PHI / 2, THETA), r"\varphi", pos="center")
    b = np.linspace(0, THETA, 20)
    c.path([(0.4 * math.cos(t), 0.4 * math.sin(t), 0) for t in b], color="ink", width=0.6)
    c.label((0.5 * math.cos(THETA / 2), 0.5 * math.sin(THETA / 2), 0), r"\theta", pos="below")
    c.point(P)
    q = cam.project(P)
    c.segment(q + (0.04, 0.04), (0.98, 0.9), color="muted", width=0.4)
    c.label((0.98, 0.9), r"\mathbf{r}(\varphi, \theta)", pos="above right")
