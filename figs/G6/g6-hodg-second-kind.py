"""G6, Chapter 4, fig:hodg-second-kind. Level curves of the dipole function on the square torus.

The function is Re zeta(z) - pi x for the lattice Z + iZ. Since zeta(z) = pi z + pi cot(pi z) + the sum over n >= 1 of
pi cot(pi (z + in)) + pi cot(pi (z - in)), it is the real part of the cotangents alone. The program checks both
periods, the behaviour near 0 and the agreement with the series of ex:hodg-second-kind-torus, and draws level curves by
marching squares on a grid of 160 x 160 squares. On x = 0 and on x = 1/2 the function is 0.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure


def dipole(z):
    """Re zeta(z) - pi x for the lattice Z + iZ, by the series of cotangents over the rows of the lattice."""
    z = np.asarray(z, dtype=complex)
    s = 1 / np.tan(math.pi * z)
    for n in range(1, 9):
        s = s + 1 / np.tan(math.pi * (z + 1j * n)) + 1 / np.tan(math.pi * (z - 1j * n))
    return math.pi * s.real


# the function has both periods, and it is Re(1/z) near 0
for z in (0.31 + 0.12j, -0.2 + 0.4j, 0.45 - 0.33j):
    assert abs(dipole(z) - dipole(z + 1)) < 1e-9 and abs(dipole(z) - dipole(z + 1j)) < 1e-9
    e = 0.01 * z / abs(z)
    assert abs(dipole(e) - (1 / e).real) < 0.05
    # and a direct sum over a symmetric square of the lattice agrees
    d = 1 / z + sum(1 / (z - w) + 1 / w + z / w ** 2 for m in range(-60, 61) for n in range(-60, 61)
                    if (w := complex(m, n)) != 0)
    assert abs(dipole(z) - (d.real - math.pi * z.real)) < 1e-2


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


M = 160
XS = np.linspace(-0.5, 0.5, M + 1)
Z = XS[:, None] + 1j * XS[None, :]
Z[M // 2, M // 2] = 1e-9j
F = dipole(Z)
assert np.max(np.abs(F[0])) < 1e-9 and np.max(np.abs(np.delete(F[M // 2], M // 2))) < 1e-9
HALF_X = XS[M // 2:]
LEVELS = (0.4, 0.9, 1.5, 2.3, 3.5, 5.5, 9.0)
RIGHT = {v: contour(HALF_X, XS, F[M // 2:, :], v) for v in LEVELS}

ALT = ("The unit square with centre p. A dashed vertical line passes through p, and the left and right sides are "
       "dashed too. On each side of p closed curves touch the line at p, small ones nearly circles, larger ones "
       "flattened by the sides of the square. On each side one more curve runs from p to the top and to the bottom "
       "of the square, and one runs from the top to the bottom near the outer side. The right half and the left half "
       "are mirror images in two colours.")


@figure("g6-hodg-second-kind", size=(FULL * 0.55, 2.4), alt=ALT)
def plot(ax):
    for v, runs in RIGHT.items():
        for run in runs:
            ax.path(run, color="series1", width=0.7)
            ax.path([(-x, y) for x, y in run], color="series2", width=0.7)
    ax.segment((-0.5, -0.5), (0.5, -0.5), width=0.8)
    ax.segment((-0.5, 0.5), (0.5, 0.5), width=0.8)
    for x in (-0.5, 0, 0.5):
        ax.segment((x, -0.5), (x, 0.5), width=0.8, dash="dashed")
    ax.point((0, 0), r=1.7)
    ax.label((0.5, 0), r"\operatorname{Re} v = 0", pos="right", size="footnotesize")
    ax.label((0.25, 0.5), r"\operatorname{Re} v > 0", pos="above", size="footnotesize", color="series1")
    ax.label((-0.25, 0.5), r"\operatorname{Re} v < 0", pos="above", size="footnotesize", color="series2")
    ax.label((0.052, 0), "p", pos="center", size="footnotesize")
