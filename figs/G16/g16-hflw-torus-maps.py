"""G16, Chapter 3, fig:hflw-torus-maps. A translation of the torus and the time-one map of a Hamiltonian flow.

(a) The grid and a strip after the translation by (1/3, 0). (b) The image of the grid of nine lines in each direction
under the flow of H = 0.025 (cos 2 pi x + cos 2 pi y) at the time 1, by Runge-Kutta steps. The program asserts
that H is constant along the flow, that the map keeps the area, that the four critical points do not move and that each
other point of a grid moves.
"""

import math

import numpy as np

from mhb.figlib import figure, style

EPS = 0.025
TAU = 2 * math.pi


def H(z):
    return EPS * (np.cos(TAU * z[..., 0]) + np.cos(TAU * z[..., 1]))


def X(z):
    return TAU * EPS * np.stack([-np.sin(TAU * z[..., 1]), np.sin(TAU * z[..., 0])], axis=-1)


def phi(z, n=60):
    z = np.array(z, float)
    h = 1 / n
    for _ in range(n):
        a = X(z)
        b = X(z + h * a / 2)
        c = X(z + h * b / 2)
        z = z + h * (a + 2 * b + 2 * c + X(z + h * c)) / 6
    return z


G = np.stack(np.meshgrid(np.arange(40) / 40, np.arange(40) / 40, indexing="ij"), axis=-1)
W = phi(G)
assert np.allclose(H(W), H(G), atol=1e-8)
still = np.hypot(*(np.moveaxis(W - G, -1, 0))) < 1e-9
assert sorted(map(tuple, G[still].tolist())) == [(0, 0), (0, 0.5), (0.5, 0), (0.5, 0.5)]
e = 1e-5
dx, dy = (phi(G + [e, 0]) - phi(G - [e, 0])) / (2 * e), (phi(G + [0, e]) - phi(G - [0, e])) / (2 * e)
assert np.allclose(dx[..., 0] * dy[..., 1] - dx[..., 1] * dy[..., 0], 1, atol=1e-6)

ALT = ("Two squares. In the left one the grid is straight, and an arrow goes to the right from a blue strip at "
       "the left edge to an orange strip of the same width. In the right one the blue and the gray grid lines are "
       "bent into waves, and four dots lie at the lower left corner, the middle of the lower side, the middle of "
       "the left side and the center.")


def inside(pts):
    """The pieces of a polyline in the unit square, with the crossing points of the border."""
    out, run = [], []
    ok = [bool(np.all(p >= -1e-12) and np.all(p <= 1 + 1e-12)) for p in pts]
    for i, p in enumerate(pts):
        if i and ok[i] != ok[i - 1]:
            a, b = (pts[i - 1], p) if ok[i - 1] else (p, pts[i - 1])
            s, t = 0.0, 1.0
            for _ in range(40):
                m = (s + t) / 2
                q = a + m * (b - a)
                s, t = (m, t) if np.all(q >= 0) and np.all(q <= 1) else (s, m)
            if ok[i]:
                run = [a + s * (b - a)]
            else:
                out.append(run + [a + s * (b - a)])
                run = []
        if ok[i]:
            run.append(p)
    return [r for r in out + [run] if len(r) > 1]


@figure("g16-hflw-torus-maps", size=(5.0, 2.55), panels=2, alt=ALT)
def maps(a, b):
    s = np.linspace(0, 1, 241)
    for c in (a, b):
        c.view(-0.1, 1.1, -0.14, 1.06)
    a.region([(0, 0), (1 / 8, 0), (1 / 8, 1), (0, 1)], color="series1", k=0.7)
    a.region([(1 / 3, 0), (1 / 3 + 1 / 8, 0), (1 / 3 + 1 / 8, 1), (1 / 3, 1)], color="series2", k=0.65)
    for k in range(8):
        x = (k / 8 + 1 / 3) % 1
        a.segment((x, 0), (x, 1), color="series1", width=0.9)
        if k:
            a.segment((0, k / 8), (1, k / 8), color="muted", width=0.6)
    a.arrow((1 / 16, 0.6875), (1 / 16 + 1 / 3, 0.6875), color="ink", width=1.1)
    for k in range(8):
        for line, col, w in ((np.stack([0 * s + k / 8, s], axis=1), "series1", 0.9),
                             (np.stack([s, 0 * s + k / 8], axis=1), "muted", 0.6)):
            p = phi(line)
            for i in (-1, 0, 1):
                for j in (-1, 0, 1):
                    for run in inside(p + np.array([i, j])):
                        b.path(run, color=col, width=w)
    for c in (a, b):
        c.polygon([(0, 0), (1, 0), (1, 1), (0, 1)], color="ink", width=style.VECTOR)
        for v, t in ((0, "0"), (0.5, r"\frac12"), (1, "1")):
            c.label((v, 0), t, pos="below", size="footnotesize")
    for z in ((0, 0), (0.5, 0), (0, 0.5), (0.5, 0.5)):
        b.point(z, r=2.4)
    a.caption = r"a translation by $\frac13$"
    b.caption = "the flow of a function"
