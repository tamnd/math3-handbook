"""N4, Chapter 10, fig:lyap-quadratic. Quadratic Lyapunov functions from the Lyapunov equation.

Left: A = [[0, 1], [-2, -3]] with the eigenvalues -1 and -2. The solution of A^T P + P A = -I is
P = [[5/4, 1/4], [1/4, 1/4]], and the ellipses x^T P x = c (c = 0.25, 0.5, 1, 1.5) are crossed inward by the orbits of
x' = A x. Right: the damped pendulum x1' = x2, x2' = -sin x1 - x2/2, whose linearization at 0 has
P = [[9/4, 1/2], [1/2, 2]]. Its derivative along the nonlinear field is negative on the ellipses x^T P x = c for
0 < c < c1 = 9.28, and zero at the marked point of the ellipse c = c1 (accent). The program solves both equations as
the Go package examples/N4/lyapunov does, checks P, finds c1 on the same grid of 2000 levels and 720 angles, and checks
that the orbits decrease x^T P x inside the ellipse c1.
"""

import math

import numpy as np
from n4kit import draw_orbit, frame, portrait, rk4

from mhb.figlib import FULL, figure, style


def lyap(A, Q):
    n = len(A)
    M = np.zeros((n * n, n * n))
    for i in range(n):
        for j in range(n):
            for k in range(n):
                M[i * n + j, k * n + j] += A[k][i]
                M[i * n + j, i * n + k] += A[k][j]
    return np.linalg.solve(M, -np.asarray(Q, float).flatten()).reshape(n, n)


A = np.array([[0.0, 1.0], [-2.0, -3.0]])
P = lyap(A, np.eye(2))
assert np.allclose(P, [[1.25, 0.25], [0.25, 0.25]]) and np.all(np.linalg.eigvalsh(P) > 0)
B = np.array([[0.0, 1.0], [-1.0, -0.5]])
PB = lyap(B, np.eye(2))
assert np.allclose(PB, [[2.25, 0.5], [0.5, 2.0]])


def pend(t, x):
    return np.array([x[1], -math.sin(x[0]) - 0.5 * x[1]])


def ellipse(P, c, s):
    """The point of x^T P x = c at the parameter s, from P = L L^T."""
    L = np.linalg.cholesky(P)
    return math.sqrt(c) * np.linalg.solve(L.T, [math.cos(s), math.sin(s)])


def largest(P, cmax=20.0, nr=2000, nt=720):
    for k in range(1, nr + 1):
        c = cmax * k / nr
        for j in range(nt):
            p = ellipse(P, c, 2 * math.pi * j / nt)
            if 2 * p @ P @ pend(0, p) >= 0:
                return cmax * (k - 1) / nr, p
    return cmax, None


C1, TOUCH = largest(PB)
assert abs(C1 - 9.28) < 1e-9
ORBP = []
for s in np.linspace(0, 2 * math.pi, 3, endpoint=False) + 0.4:
    ts, xs = rk4(pend, ellipse(PB, C1 * 0.98, s), 0.0, 12.0, 1200)
    vs = np.einsum("ni,ij,nj->n", xs, PB, xs)
    assert np.all(np.diff(vs) < 1e-12)
    ORBP.append(xs)

BOXA = (-1.4, 1.4, -2.9, 2.9)
BOXB = (-3.4, 3.4, -2.6, 2.6)
ALT = ("Two panels. Left: four nested slanted ellipses about the origin, tall and thin, and orbits of a linear node "
       "that cross them inward. Right: a family of slanted ellipses about the origin, the largest one drawn in the "
       "accent colour with one marked point on it at the upper right, and three spirals that start just inside it and "
       "wind into the origin.")
H_IN = 2.3


@figure("n4-lyap-quadratic", size=(FULL, H_IN), panels=2, ratios=(1.0, 1.4), share=False, alt=ALT)
def quadratic(a, b):
    frame(a, *BOXA)
    for c in (0.25, 0.5, 1.0, 1.5):
        a.path([tuple(ellipse(P, c, s)) for s in np.linspace(0, 2 * math.pi, 145)], color="muted",
               width=style.GRID)
    starts = [(1.4, 1.2), (-1.4, -1.2), (0.6, -2.9), (-0.6, 2.9), (1.4, -2.0), (-1.4, 2.0)]
    portrait(a, A, BOXA, starts=starts, t1=10.0, n=800, at=0.2)
    a.point((0, 0), r=2.0)
    a.caption = "$\\mathbf{x}' = A\\mathbf{x}$"
    frame(b, *BOXB)
    for c in (2.0, 4.0, 6.0, 8.0):
        b.path([tuple(ellipse(PB, c, s)) for s in np.linspace(0, 2 * math.pi, 145)], color="muted",
               width=style.GRID)
    b.path([tuple(ellipse(PB, C1, s)) for s in np.linspace(0, 2 * math.pi, 145)], color="accent",
           width=style.CTRL)
    for o in ORBP:
        draw_orbit(b, o, BOXB, at=0.08, width=style.VECTOR)
    b.point(tuple(TOUCH), color="accent", r=2.0)
    b.point((0, 0), r=2.0)
    b.caption = "the damped pendulum"
