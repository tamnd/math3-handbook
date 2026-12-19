"""A1, Chapter 13, fig:svd-sphere-3d. A 3 x 3 matrix maps the unit sphere to an ellipsoid.

A = U diag(2.2, 1.3, 0.5) V^T with U and V turns about two axes (the program builds them from the angles below).
(a) The unit sphere, drawn by its circles of latitude and longitude, with the right singular vectors v1, v2, v3.
(b) Its image: an ellipsoid whose three axes are sigma_i u_i. The method: the program checks with svd_checked that the
singular values of A are 2.2, 1.3, 0.5 and that A v_i = sigma_i u_i, and maps each circle by A. Lines on the back
half are drawn lighter (the back is where the outward normal points away from the eye).
"""

import math

import numpy as np
from c13kit import svd_checked

from mhb.figlib import FULL, figure, style


def turn(axis, deg):
    t = math.radians(deg)
    c, s = math.cos(t), math.sin(t)
    i, j = [k for k in range(3) if k != axis]
    M = np.eye(3)
    M[i, i], M[i, j], M[j, i], M[j, j] = c, -s, s, c
    return M


UU = turn(2, 120) @ turn(0, 65)
VV = turn(2, 40) @ turn(0, 25)
A = UU @ np.diag([2.2, 1.3, 0.5]) @ VV.T
S, U, V = svd_checked(A)
assert np.allclose(S, (2.2, 1.3, 0.5))
for k in range(3):
    assert np.allclose(A @ V[:, k], S[k] * U[:, k])
ALT = ("Left: a wire sphere with three perpendicular unit vectors v1, v2, v3. Right: a wire ellipsoid, long in one "
       "direction, middle in another and thin in the third, with its three axes drawn as sigma_i u_i.")


def wire(c, M, n=200):
    cam = c.camera
    Minv_t = np.linalg.inv(M).T
    t = np.linspace(0, 2 * math.pi, n + 1)
    loops = []
    for lat in np.radians(np.arange(-60, 61, 30)):
        loops.append(np.stack([math.cos(lat) * np.cos(t), math.cos(lat) * np.sin(t), np.full_like(t, math.sin(lat))], 1))
    for lon in np.radians(np.arange(0, 180, 30)):
        loops.append(np.stack([np.cos(t) * math.cos(lon), np.cos(t) * math.sin(lon), np.sin(t)], 1))
    for pts in loops:
        img = pts @ M.T
        normal = pts @ Minv_t.T          # the normal of the ellipsoid at M x is M^{-T} x
        front = normal @ cam.eye > 0
        for k in range(n):
            col = "muted" if front[k] and front[k + 1] else "light"
            c.path(cam.project(img[k:k + 2]), color=col, width=style.CTRL)


@figure("a1-svd-sphere-3d", size=(FULL, 2.6), panels=2, view=(30, 20), alt=ALT)
def sphere(a, b):
    wire(a, np.eye(3))
    wire(b, A)
    for k, pa, pb in ((0, "below", "right"), (1, "right", "above"), (2, "left", "below left")):
        # the labels sit on the wire mesh: put each on a halo
        a.arrow3((0, 0, 0), V[:, k], color="accent")
        a.label(V[:, k], rf"\mathbf{{v}}_{k + 1}", pos=pa, color="accent", halo=True)
        b.arrow3((0, 0, 0), S[k] * U[:, k], color="accent")
        b.label(S[k] * U[:, k], rf"\sigma_{k + 1}\mathbf{{u}}_{k + 1}", pos=pb, color="accent", halo=True)
    a.caption = "the unit sphere"
    b.caption = "its image under $A$"
