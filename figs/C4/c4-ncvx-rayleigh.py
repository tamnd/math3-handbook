"""C4, Chapter 12, fig:ncvx-rayleigh. The Rayleigh quotient of a 3 x 3 symmetric matrix on the unit sphere.

A = [[2, 1, 0], [1, 3, 1], [0, 1, 4]] has the eigenvalues 3 + sqrt 3, 3 and 3 - sqrt 3 (the matrix of TestPower in
examples/C4/nonconvex). In the orthonormal basis of its eigenvectors v1, v2, v3 the quotient on the sphere is
R(u) = (3 + sqrt 3) u1^2 + 3 u2^2 + (3 - sqrt 3) u3^2. The figure shows the sphere from two opposite directions, with
level curves of R: closed curves around the maxima +-v1 and the minima +-v3, and the level R = 3, two great circles
u1 = +-u3 that cross at the saddles +-v2. The program checks the eigenvalues and eigenvectors of A, that each curve
lies on its level, and that the six critical points have the gradient 0 on the sphere."""

import math

import numpy as np

from mhb.figlib import FULL, figure

A = np.array([[2.0, 1, 0], [1, 3, 1], [0, 1, 4]])
S3 = math.sqrt(3)
LAM = (3 + S3, 3.0, 3 - S3)
W, V = np.linalg.eigh(A)
assert np.allclose(sorted(W, reverse=True), LAM, atol=1e-12)
v1 = np.array([1, 1 + S3, 2 + S3])
assert np.allclose(A @ v1, LAM[0] * v1, atol=1e-12)


def R(u):
    return sum(l * x * x for l, x in zip(LAM, u))


for i in range(3):
    e = np.eye(3)[i]
    grad = 2 * (np.array(LAM) * e - R(e) * e)                  # the gradient of R on the sphere at e_i
    assert np.allclose(grad, 0)


def level(c, n=240):
    """The level curves R = c on the sphere, as lists of unit vectors (u1, u2, u3)."""
    t = np.linspace(0, 2 * math.pi, n)
    out = []
    if c > LAM[1]:                                              # around +-v1
        for s in (1, -1):
            u23 = np.stack([np.cos(t), np.sin(t)])
            u1 = s * np.sqrt(((c - LAM[1]) * u23[0] ** 2 + (c - LAM[2]) * u23[1] ** 2) / (LAM[0] - c))
            pts = np.stack([u1, u23[0], u23[1]], axis=1)
            out.append(pts / np.linalg.norm(pts, axis=1)[:, None])
    elif c < LAM[1]:                                            # around +-v3
        for s in (1, -1):
            u12 = np.stack([np.cos(t), np.sin(t)])
            u3 = s * np.sqrt(((LAM[0] - c) * u12[0] ** 2 + (LAM[1] - c) * u12[1] ** 2) / (c - LAM[2]))
            pts = np.stack([u12[0], u12[1], u3], axis=1)
            out.append(pts / np.linalg.norm(pts, axis=1)[:, None])
    else:                                                       # the great circles u1 = +-u3
        for s in (1, -1):
            pts = np.stack([np.cos(t) / math.sqrt(2), np.sin(t), s * np.cos(t) / math.sqrt(2)], axis=1)
            out.append(pts / np.linalg.norm(pts, axis=1)[:, None])
    return out


LEVELS = (4.55, 4.1, 3.55, 3.0, 2.45, 1.9, 1.45)
for c in LEVELS:
    for curve in level(c):
        assert all(abs(R(u) - c) < 1e-9 for u in curve)

D = np.array([0.8, 1.0, 0.7])
D /= np.linalg.norm(D)
E1 = np.cross([0, 0, 1.0], D)
E1 /= np.linalg.norm(E1)
E2 = np.cross(D, E1)


def screen(u, s):
    """The orthographic view from the direction s D: (x, y) on the screen, and whether u faces the viewer."""
    d, e1 = s * D, s * E1
    return (float(u @ e1), float(u @ E2)), float(u @ d) > 0


ALT = ("Two discs, the unit sphere seen from two opposite directions, in the coordinates of the eigenvectors of A. "
       "Level curves of the Rayleigh quotient form small closed loops around a filled dot marked max (the eigenvector "
       "v1 or -v1), loops around a filled dot marked min (v3 or -v3), and two thick great circles of the level 3 that "
       "cross at a hollow dot marked saddle (v2 or -v2). Each disc shows one maximum, one minimum and one saddle.")


@figure("c4-ncvx-rayleigh", size=(FULL, 2.5), panels=2, alt=ALT)
def rayleigh(a, b):
    a.caption = r"the side of $v_1$, $v_2$, $v_3$"
    b.caption = r"the side of $-v_1$, $-v_2$, $-v_3$"
    for cv, s, names in ((a, 1, ("v_1", "v_2", "v_3")), (b, -1, ("-v_1", "-v_2", "-v_3"))):
        cv.view(-1.25, 1.25, -1.2, 1.2)
        cv.circle((0, 0), 1.0, color="ink", width=0.6)
        for c in LEVELS:
            for curve in level(c):
                run = []
                for u in curve:
                    p, vis = screen(u, s)
                    if vis:
                        run.append(p)
                    elif run:
                        if len(run) > 1:
                            cv.path(run, color="accent" if c == 3.0 else "muted", width=1.0 if c == 3.0 else 0.5)
                        run = []
                if len(run) > 1:
                    cv.path(run, color="accent" if c == 3.0 else "muted", width=1.0 if c == 3.0 else 0.5)
        for i, (name, kind) in enumerate(zip(names, ("max", "saddle", "min"))):
            p, vis = screen(s * np.eye(3)[i], s)
            assert vis
            cv.point(p, color="ink", hollow=(kind == "saddle"), r=1.8)
            cv.label(p, f"{name}\\ \\text{{{kind}}}", pos="below right", size="footnotesize", halo=True)
