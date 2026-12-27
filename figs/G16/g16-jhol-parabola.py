"""G16, Chapter 9, fig:jhol-parabola. The surface w = z^2 over the unit disc and another surface with its boundary.

The program integrates the area element sqrt(det(I + Df^T Df)) of both graphs in the space of dimension 4. It asserts
that the first area is 3 pi, that the second is larger, and that the integral of omega_0 is 3 pi for both.
"""

import math

import numpy as np

from mhb.figlib import figure, tint

BUMP = 0.8


def graph(x, y, b):
    """The value w = z^2 + b (1 - |z|^2) and its two partial derivatives."""
    z = x + 1j * y
    return z**2 + b * (1 - abs(z)**2), 2 * z - 2 * b * x, 2j * z - 2 * b * y


def measures(b, n=80, m=96):
    """The area of the graph and the integral of omega_0 over it, by quadrature in polar coordinates."""
    g, c = np.polynomial.legendre.leggauss(n)
    r, th = np.meshgrid((g + 1) / 2, 2 * math.pi * np.arange(m) / m, indexing="ij")
    dA = np.broadcast_to((c / 2)[:, None], r.shape) * r * 2 * math.pi / m
    _, p, q = graph(r * np.cos(th), r * np.sin(th), b)
    E, F, G = 1 + abs(p)**2, (p.conj() * q).real, 1 + abs(q)**2
    return float(np.sum(np.sqrt(E * G - F**2) * dA)), float(np.sum((1 + (p.conj() * q).imag) * dA))


def hidden(p, cells, camera):
    """Whether a cell of the surface is between the eye and the point p."""
    x, d = camera.project(p), camera.depth(p)
    for c in cells:
        for tri in (c[:3], [c[0], c[2], c[3]]):
            (o, u, v), e = camera.project(np.array(tri)), camera.depth(np.array(tri))
            M = np.array([u - o, v - o]).T
            if abs(np.linalg.det(M)) > 1e-12:
                s, t = np.linalg.solve(M, x - o)
                if min(s, t, 1 - s - t) > 0 and e[0] + s * (e[1] - e[0]) + t * (e[2] - e[0]) > d + 0.05:
                    return True
    return False


AREAS = {b: measures(b) for b in (0.0, BUMP)}
assert math.isclose(AREAS[0.0][0], 3 * math.pi, rel_tol=1e-9)
assert all(math.isclose(form, 3 * math.pi, rel_tol=1e-9) for _, form in AREAS.values())
assert AREAS[BUMP][0] > 3 * math.pi + 0.3
w0 = np.linspace(0, 2 * math.pi, 65)
assert np.allclose(graph(np.cos(w0), np.sin(w0), 0)[0], graph(np.cos(w0), np.sin(w0), BUMP)[0])

ALT = ("Two panels, each with a surface over a disc that is drawn as a net of blue cells. Both surfaces have the same "
       "orange boundary curve, which goes up two times and down two times. On the left the surface is a saddle. On the "
       "right the middle part is pushed up.")


@figure("g16-jhol-parabola", size=(5.0, 2.3), panels=2, view=(-62, 30), target=(0, 0, 0), alt=ALT)
def draw(a, b):
    R, T = 7, 56
    for c, bump in ((a, 0.0), (b, BUMP)):
        def P(i, j):
            r, th = i / R, 2 * math.pi * j / T
            x, y = r * math.cos(th), r * math.sin(th)
            return (x, y, float(graph(x, y, bump)[0].real))

        cells = [[P(i, j), P(i + 1, j), P(i + 1, j + 1), P(i, j + 1)] for i in range(R) for j in range(T)]
        depth = lambda pts: float(np.mean(c.camera.depth(pts)))
        for pts in sorted(cells, key=depth):   # from the farthest to the nearest
            c.path(pts, color="series1", width=0.3, closed=True, fill=tint("series1", 0.75))
        for j in range(T):
            if not hidden(P(R, j + 0.5), cells, c.camera):
                c.path([P(R, j - 0.1), P(R, j + 1.1)], color="series2", width=1.5)
    a.caption = "the complex curve"
    b.caption = "another surface"
