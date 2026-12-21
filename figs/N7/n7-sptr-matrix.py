"""N7, Chapter 8, fig:sptr-matrix. The level curves of the norm of the resolvent of a 3 x 3 matrix.

The matrix A has the rows (0, 1, 0), (-1, 0, 1) and (0, 0, -1), with the eigenvalues i, -i and -1. The norm of
(z - A)^(-1) is the reciprocal of the least singular value of z - A. The program computes it on a grid and traces the
level curves for 1, 2, 4 and 8 by marching squares. It checks the eigenvalues, that each curve keeps a distance of at
least 1/level from the spectrum (since the norm is at least 1/dist(z, spectrum)), that the regions shrink as the
level grows, and that the curves for 1 and 2 are single loops and those for 4 and 8 are three loops, one around each
eigenvalue.
"""

import numpy as np

from mhb.figlib import figure

A = np.array([[0, 1, 0], [-1, 0, 1], [0, 0, -1]], dtype=complex)
EIG = [1j, -1j, -1]
LEVELS = [1, 2, 4, 8]
X0, X1, Y0, Y1 = -2.5, 1.5, -2.4, 2.4
NX, NY = 241, 289


def resolvent_norm(z):
    s = np.linalg.svd(z[..., None, None] * np.eye(3) - A, compute_uv=False)
    with np.errstate(divide="ignore"):
        return 1 / s[..., -1]


XS, YS = np.linspace(X0, X1, NX), np.linspace(Y0, Y1, NY)
GX, GY = np.meshgrid(XS, YS)
F = resolvent_norm(GX + 1j * GY)


def contour(level):
    """The level curves of F for `level`, as lists of points, by marching squares on the grid."""
    up = F > level

    def cross(i, j, k, l):
        a, b = F[i, j], F[k, l]
        t = (level - a) / (b - a)
        return (XS[j] + t * (XS[l] - XS[j]), YS[i] + t * (YS[k] - YS[i]))

    links = {}
    for i in range(NY - 1):
        for j in range(NX - 1):
            corners = [(i, j), (i, j + 1), (i + 1, j + 1), (i + 1, j)]
            edges = []
            for e in range(4):
                p, q = corners[e], corners[(e + 1) % 4]
                if up[p] != up[q]:
                    edges.append((min(p, q), max(p, q)))
            if len(edges) == 4:
                centre = F[i:i + 2, j:j + 2].mean() > level
                if centre == up[i, j]:
                    pairs = [(edges[0], edges[1]), (edges[2], edges[3])]
                else:
                    pairs = [(edges[0], edges[3]), (edges[1], edges[2])]
            elif len(edges) == 2:
                pairs = [(edges[0], edges[1])]
            else:
                pairs = []
            for u, v in pairs:
                links.setdefault(u, []).append(v)
                links.setdefault(v, []).append(u)
    loops, seen = [], set()
    for start in links:
        if start in seen:
            continue
        chain, prev, cur = [start], None, start
        seen.add(start)
        while True:
            nxt = [v for v in links[cur] if v != prev and v not in seen]
            if not nxt:
                break
            prev, cur = cur, nxt[0]
            seen.add(cur)
            chain.append(cur)
        loops.append([cross(*u[0], *u[1]) for u in chain])
    return loops


CURVES = {lev: contour(lev) for lev in LEVELS}

assert max(min(abs(np.linalg.eigvals(A) - e)) for e in EIG) < 1e-12
for lev, loops in CURVES.items():
    for loop in loops:
        for x, y in loop:
            assert min(abs(complex(x, y) - e) for e in EIG) > 1 / lev - 0.02
            assert X0 < x < X1 and Y0 < y < Y1
assert all((F > b).sum() < (F > a).sum() for a, b in zip(LEVELS, LEVELS[1:]))
assert len(CURVES[1]) == len(CURVES[2]) == 1 and len(CURVES[4]) == len(CURVES[8]) == 3

ALT = ("The complex plane with three dots at the eigenvalues i, -i and -1. Around them, four sets of level curves of "
       "the norm of the resolvent. The curve for the level 1 is one large closed curve that encloses all three dots. "
       "The curve for the level 2 is a smaller closed curve around all three dots. For the levels 4 and 8 there are "
       "three loops each, one around each dot, and the loops for 8 are the smallest.")


@figure("n7-sptr-matrix", size=(2.6, 2.9), aspect="equal", alt=ALT)
def matrix(c):
    c.view(X0, X1, Y0, Y1)
    c.segment((X0, 0), (X1, 0), color="muted", width=0.4)
    c.segment((0, Y0), (0, Y1), color="muted", width=0.4)
    for i, lev in enumerate(LEVELS):
        for loop in CURVES[lev]:
            c.path(loop[::2], color="accent", width=0.5 + 0.25 * i, closed=True)
    for e, name in ((1j, "i"), (-1j, "-i"), (-1, "-1")):
        c.point((e.real, e.imag), r=1.6)
        c.label((e.real, e.imag), name, pos="above right", size="scriptsize", gap=1.2, halo=True)
    for lev in (1, 2):
        top = max(CURVES[lev][0], key=lambda p: p[1])
        c.label(top, str(lev), pos="above", size="scriptsize", color="accent", gap=1.5, halo=True)
