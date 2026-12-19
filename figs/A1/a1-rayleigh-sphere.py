"""A1, Chapter 12, fig:rayleigh-sphere. The Rayleigh quotient of A = diag(3, 2, 1) on the unit sphere.

On the sphere R(x) = x^T A x = 3x^2 + 2y^2 + z^2. Its largest value 3 is at +-e1, its smallest value 1 at +-e3, and
at +-e2 the value 2 is a saddle: it grows toward e1 and falls toward e3. The method: the program draws the front half
of the sphere as small patches (those whose normal points to the eye), tinted by R, darker for larger values, and
checks R at the three marked points and that R stays in [1, 3] on all patches.
"""

import math

import numpy as np

from mhb.figlib import HALF, figure, tint

A = np.diag([3.0, 2.0, 1.0])
VIEW = (25, 22)


def R(x):
    return float(x @ A @ x) / float(x @ x)


def sph(t, p):
    return np.array([math.cos(t) * math.cos(p), math.cos(t) * math.sin(p), math.sin(t)])


for e, val in ((np.eye(3)[0], 3), (np.eye(3)[1], 2), (np.eye(3)[2], 1)):
    assert R(e) == val
ALT = ("A sphere shaded by the value of the Rayleigh quotient: darkest at the points on the first axis, lightest at "
       "the poles on the third axis, and a saddle point on the second axis.")


@figure("a1-rayleigh-sphere", size=(HALF, 2.6), view=VIEW, alt=ALT)
def rayleigh(c):
    cam = c.camera
    nt, np_ = 18, 36
    patches = []
    for i in range(nt):
        for j in range(np_):
            t0, t1 = -math.pi / 2 + math.pi * i / nt, -math.pi / 2 + math.pi * (i + 1) / nt
            p0, p1 = 2 * math.pi * j / np_, 2 * math.pi * (j + 1) / np_
            pts = [sph(t0, p0), sph(t0, p1), sph(t1, p1), sph(t1, p0)]
            m = np.mean(pts, axis=0)
            if m @ cam.eye <= 0:
                continue
            r = R(m)
            assert 1 - 1e-9 <= r <= 3 + 1e-9
            patches.append((float(cam.depth(m)), pts, r))
    patches.sort(key=lambda t: t[0])
    for _, pts, r in patches:
        k = 0.92 - 0.55 * (r - 1) / 2
        c.path(cam.project(np.array(pts)), color=tint("accent", k), width=0.2, closed=True, fill=tint("accent", k))
    t = np.linspace(0, 2 * math.pi, 200)
    rim = np.cross(cam.eye, [0, 0, 1.0])
    rim /= np.linalg.norm(rim)
    up = np.cross(cam.eye, rim)
    c.path(cam.project(np.outer(np.cos(t), rim) + np.outer(np.sin(t), up)), color="ink", width=0.5)
    c.point(np.eye(3)[0], r"R(\mathbf{e}_1) = 3", pos="below")
    c.point(np.eye(3)[1])
    c.label(np.eye(3)[1], r"R(\mathbf{e}_2) = 2", pos="right", gap=8.0)
    c.point(np.eye(3)[2])
    c.label(np.eye(3)[2], r"R(\mathbf{e}_3) = 1", pos="above", gap=6.0)
