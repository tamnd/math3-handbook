"""G6, Chapter 4, fig:hodg-opening. A dipole function on a surface of genus 2 glued from an L.

The polygon of ex:hodg-l-shape with a = 3/4 and b = 3/5 is cut into squares of side 1/80, and opposite sides are glued.
On the vertices of the glued grid the program solves the discrete Laplace equation with a dipole at p: at each vertex
the sum over the neighbours minus the degree times the value is 0, except at the two neighbours of p on the left and
on the right, where it is 2 pi/(2h) and -2 pi/(2h). The conjugate gradient method finds the solution of mean 0. The
program checks that the glued grid has Euler characteristic -2, that one vertex has twelve neighbours, and that near p
the solution is Re(1/z) up to a constant. Level curves come from marching squares in the polygon, so a curve that
leaves by a side comes back at the matching point of its partner.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

N, NA, NB = 80, 60, 48                          # squares on the sides 1, a, b
H = 1 / N
A, B = NA / N, NB / N
P0 = (42, 36)                                   # the vertex p


def inside(i, j):
    return 0 <= i and 0 <= j and ((i < N and j < N + NB) or (i < N + NA and j < N))


CELLS = [(i, j) for i in range(N + NA) for j in range(N + NB) if inside(i, j)]
VERTS = sorted({(i + a, j + b) for i, j in CELLS for a in (0, 1) for b in (0, 1)})
ROOT = {v: v for v in VERTS}


def find(v):
    while ROOT[v] != v:
        v = ROOT[v]
    return v


def glue(v, w):
    ROOT[find(v)] = find(w)


for j in range(N + 1):
    glue((0, j), (N + NA, j))
for j in range(N, N + NB + 1):
    glue((0, j), (N, j))
for i in range(N + 1):
    glue((i, 0), (i, N + NB))
for i in range(N, N + NA + 1):
    glue((i, 0), (i, N))
NAME = {v: k for k, v in enumerate(sorted({find(v) for v in VERTS}))}
IDX = {v: NAME[find(v)] for v in VERTS}
# each square owns its bottom and its left edge
EDGES = np.array([(IDX[i, j], IDX[i + 1, j]) for i, j in CELLS] + [(IDX[i, j], IDX[i, j + 1]) for i, j in CELLS])
assert len(NAME) - len(EDGES) + len(CELLS) == -2
DEG = np.bincount(EDGES.ravel())
assert sorted(set(DEG)) == [4, 12] and np.sum(DEG == 12) == 1


def laplace(u):
    d = u[EDGES[:, 1]] - u[EDGES[:, 0]]
    return (np.bincount(EDGES[:, 0], weights=d, minlength=len(u))
            - np.bincount(EDGES[:, 1], weights=d, minlength=len(u)))


def solve(f):
    """The solution of mean 0 of laplace(u) = f, by conjugate gradients for minus the Laplacian."""
    u, r = np.zeros(len(f)), -f
    p, rr = r.copy(), r @ r
    for _ in range(5000):
        q = -laplace(p)
        s = rr / (p @ q)
        u, r = u + s * p, r - s * q
        new = r @ r
        if new < 1e-20:
            break
        p, rr = r + new / rr * p, new
    return u - u.mean()


RHS = np.zeros(len(NAME))
RHS[IDX[P0[0] - 1, P0[1]]] = 2 * math.pi / (2 * H)
RHS[IDX[P0[0] + 1, P0[1]]] = -2 * math.pi / (2 * H)
U = solve(RHS)
assert np.max(np.abs(laplace(U) - RHS)) < 1e-6
F = np.full((N + NA + 1, N + NB + 1), np.nan)
for (i, j), k in IDX.items():
    F[i, j] = U[k]
C0 = (F[P0[0] + 8, P0[1]] + F[P0[0] - 8, P0[1]]) / 2
for m, n in ((8, 0), (-8, 0), (6, 6), (0, 8), (-6, 7)):
    z = complex(m, n) * H
    assert abs(F[P0[0] + m, P0[1] + n] - C0 - (1 / z).real) < 0.25
F -= C0
LEVELS = [s * v for v in (0.35, 0.8, 1.4, 2.2, 3.4, 5.2, 8) for s in (1, -1)] + [0.0]
XS, YS = np.arange(N + NA + 1) * H, np.arange(N + NB + 1) * H


def contour(xs, ys, F, level):
    """The level curves of the grid function F[i, j] at (xs[i], ys[j]), by marching squares, as polylines."""
    G = F - level
    G = np.where(G == 0, 1e-12, G)
    links = {}

    def cut(a, b):
        t = G[a] / (G[a] - G[b])
        return (xs[a[0]] + t * (xs[b[0]] - xs[a[0]]), ys[a[1]] + t * (ys[b[1]] - ys[a[1]]))

    pts = {}
    for i in range(len(xs) - 1):
        for j in range(len(ys) - 1):
            c = [(i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1)]
            if not all(np.isfinite(G[q]) for q in c):
                continue
            cross = []
            for k in range(4):
                a, b = sorted((c[k], c[(k + 1) % 4]))
                if (G[a] > 0) != (G[b] > 0):
                    pts.setdefault((a, b), cut(a, b))
                    cross.append((a, b))
            if len(cross) == 4 and G[c[0]] + G[c[1]] + G[c[2]] + G[c[3]] > 0 and G[c[0]] > 0:
                cross = cross[1:] + cross[:1]
            for k in range(0, len(cross), 2):
                links.setdefault(cross[k], []).append(cross[k + 1])
                links.setdefault(cross[k + 1], []).append(cross[k])
    out, seen = [], set()
    for start in sorted(links, key=lambda q: len(links[q])):        # open curves first
        if start in seen:
            continue
        run, q = [start], start
        seen.add(q)
        while True:
            nxt = [r for r in links[q] if r not in seen]
            if not nxt:
                break
            q = nxt[0]
            seen.add(q)
            run.append(q)
        if len(run) > 2 and run[0] in links[run[-1]]:
            run.append(run[0])
        out.append([pts[r] for r in run])
    return out


CURVES = {v: contour(XS, YS[:N + 1], F[:, :N + 1], v) + contour(XS[:N + 1], YS[N:], F[:N + 1, N:], v) for v in LEVELS}

ALT = ("An L-shaped polygon. Its opposite sides carry the letters A, B, C and D in pairs. Level curves fill it. Near a "
       "point p in the lower left square they are small ovals through p on its left and on its right, like the level "
       "curves of the real part of 1/z. Farther away they bend, leave the polygon by its sides and come back at the "
       "matching points of the partner sides.")


@figure("g6-hodg-opening", size=(FULL * 0.62, 2.95), alt=ALT)
def plot(ax):
    L = [(0, 0), (1 + A, 0), (1 + A, 1), (1, 1), (1, 1 + B), (0, 1 + B)]
    for v, runs in CURVES.items():
        col = "muted" if v == 0 else "series1" if v > 0 else "series2"
        for run in runs:
            if len(run) > 3:
                run = run[:1] + run[1:-1:2] + run[-1:]
            ax.path(run, color=col, width=0.6)
    ax.polygon(L, color="ink", width=1.0)
    ax.segment((1, 0), (1, 0.03), width=0.6)
    ax.segment((0, 1), (0.03, 1), width=0.6)
    p = (P0[0] * H, P0[1] * H)
    ax.point(p, r=1.6)
    ax.label(p, "p", pos="above", size="footnotesize", gap=9, halo=True)
    for q, s, pos in (((0, 0.5), "A", "left"), ((1 + A, 0.5), "A", "right"), ((0, 1 + B / 2), "B", "left"),
                      ((1, 1 + B / 2), "B", "right"), ((0.5, 0), "C", "below"), ((0.5, 1 + B), "C", "above"),
                      ((1 + A / 2, 0), "D", "below"), ((1 + A / 2, 1), "D", "above")):
        ax.label(q, s, pos=pos, size="footnotesize")
