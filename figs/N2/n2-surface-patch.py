"""N2, Chapter 14, fig:surf-patch.

A parametrized surface. The left panel is the parameter domain D = [pi/6, pi/2] x [0, pi/2] in the (phi, theta)-plane
with a grid of 4 x 4 cells and the marked point (phi0, theta0) = (pi/3, pi/4). The right panel is its image under
r(phi, theta) = (sin phi cos theta, sin phi sin theta, cos phi), a piece of the unit sphere, with the images of the
grid lines: circles of latitude (phi constant) and meridians (theta constant), and the image of the marked point.

The method: the program draws the piece as small quadrilaterals in depth order, then the images of the grid lines.
It checks that the grid points lie on the unit sphere, that the normal r_phi x r_theta is not 0 inside D, and that
every quadrilateral faces the eye, so that no part of the piece is hidden.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure, tint

P0, P1, T0, T1 = math.pi / 6, math.pi / 2, 0.0, math.pi / 2
PHI0, THETA0 = math.pi / 3, math.pi / 4
VIEW = (40, 22)


def r(p, t):
    return np.array([math.sin(p) * math.cos(t), math.sin(p) * math.sin(t), math.cos(p)])


def normal(p, t):
    rp = np.array([math.cos(p) * math.cos(t), math.cos(p) * math.sin(t), -math.sin(p)])
    rt = np.array([-math.sin(p) * math.sin(t), math.sin(p) * math.cos(t), 0.0])
    return np.cross(rp, rt)


for p in np.linspace(P0, P1, 5):
    for t in np.linspace(T0, T1, 5):
        assert abs(np.linalg.norm(r(p, t)) - 1) < 1e-12
        assert np.linalg.norm(normal(p, t)) > 0.49
ALT = ("Two panels. On the left, a rectangle in the plane with the axes phi and theta, divided by a grid into 16 "
       "cells, with one marked point. On the right, a curved piece of a sphere seen from outside, divided by circles "
       "of latitude and by meridians into 16 curved cells, with the image of the marked point.")


@figure("n2-surface-patch", size=(FULL, 2.3), panels=2, view=VIEW, share=False, ratios=(1, 1.1), alt=ALT)
def patch(left, right):
    # the parameter domain
    left.axes(0, 1.95, 0, 1.85, xlabel=r"\varphi", ylabel=r"\theta", xticks=[P0, P1], yticks=[T1],
              xticklabels=[r"\pi/6", r"\pi/2"], yticklabels=[r"\pi/2"])
    left.region([(P0, T0), (P1, T0), (P1, T1), (P0, T1)], color="accent", k=0.85)
    for p in np.linspace(P0, P1, 5):
        left.segment((p, T0), (p, T1), color="accent", width=0.6)
    for t in np.linspace(T0, T1, 5):
        left.segment((P0, t), (P1, t), color="accent", width=0.6)
    left.point((PHI0, THETA0))
    left.label((PHI0, THETA0), r"(\varphi_0, \theta_0)", pos="above right", gap=3.5, halo=True)
    left.label((P1 + 0.2, T1 - 0.1), "D", pos="center")
    # the image on the sphere
    cam = right.camera
    quads = []
    n = 16
    for i in range(n):
        for j in range(n):
            p0, p1 = P0 + (P1 - P0) * i / n, P0 + (P1 - P0) * (i + 1) / n
            t0, t1 = T0 + (T1 - T0) * j / n, T0 + (T1 - T0) * (j + 1) / n
            pts = [r(p0, t0), r(p1, t0), r(p1, t1), r(p0, t1)]
            m = np.mean(pts, axis=0)
            assert m @ cam.eye > 0
            quads.append((float(cam.depth(m)), pts, 0.93 - 0.25 * float(m @ cam.eye)))
    quads.sort(key=lambda q: q[0])
    for _, pts, k in quads:
        right.path(cam.project(np.array(pts)), color=tint("accent", k), width=0.2, closed=True,
                   fill=tint("accent", k))
    s = np.linspace(0, 1, 40)
    for p in np.linspace(P0, P1, 5):
        right.path([r(p, T0 + (T1 - T0) * a) for a in s], color="accent", width=0.6)
    for t in np.linspace(T0, T1, 5):
        right.path([r(P0 + (P1 - P0) * a, t) for a in s], color="accent", width=0.6)
    right.arrow3((0, 0, 0), (1.35, 0, 0), color="muted", width=0.5, label="x", pos="left")
    right.arrow3((0, 0, 0), (0, 1.35, 0), color="muted", width=0.5, label="y", pos="right")
    right.arrow3((0, 0, 0), (0, 0, 1.3), color="muted", width=0.5, label="z", pos="above")
    right.point(r(PHI0, THETA0))
    right.label(r(PHI0, THETA0), r"\mathbf{r}(\varphi_0, \theta_0)", pos="above right", gap=3.5, halo=True)
    right.label(r(1.25, 1.15), "S", pos="center")
