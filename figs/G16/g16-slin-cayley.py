"""G16, Chapter 1, fig:slin-cayley. The tamed complex structures of the plane: the half plane and the disc.

The disc has the circles |w| = 1/4, 1/2, 7/10 and four diameters. The program maps each curve to the half plane by
sigma = i(1 - w)/(1 + w). For sample points it builds the matrix J of sigma, asserts J^2 = -1 and that the Cayley
transform (J + J_0)^{-1}(J - J_0) is the map z -> w conj(z), to 1e-12.
"""

import math

import numpy as np

from mhb.figlib import figure

J0 = np.array([[0.0, -1.0], [1.0, 0.0]])


def sigma(w):
    return 1j * (1 - w) / (1 + w)


def structure(s):
    """The matrix J with the complex coordinate q + s p."""
    c = 1 / s.imag
    a = -s.real * c
    return np.array([[a, -(1 + a * a) / c], [c, -a]])


for w in (0.3 + 0.2j, -0.5j, -0.6 + 0.1j, 0.0):
    J = structure(sigma(complex(w)))
    assert np.max(abs(J @ J + np.eye(2))) < 1e-12
    M = np.linalg.solve(J + J0, J - J0)
    w = complex(w)
    assert np.max(abs(M - np.array([[w.real, w.imag], [w.imag, -w.real]]))) < 1e-12   # z -> w conj(z)
    v = np.array([1.0, 0.0])
    assert abs(complex(*(J @ v)) .real + sigma(w) * (J @ v)[1] - 1j) < 1e-12   # f(Jv) = i f(v) for v = e_1

T = np.linspace(0, 2 * math.pi, 241)
RADII = (0.25, 0.5, 0.7)
X0, X1, Y1 = -3.1, 3.1, 4.1
ALT = ("Two panels. The first is the upper half plane with nested circles round the point i and with three arcs "
       "and a vertical half line through i that end on the real line. The second is a disc with concentric circles and four diameters, in the same "
       "colors. A dot marks i in the first and 0 in the second.")


def pieces(z):
    """The parts of the curve z inside the window of the half plane."""
    out, run = [], []
    for s in z:
        if X0 <= s.real <= X1 and 0 <= s.imag <= Y1:
            run.append((s.real, s.imag))
        elif run:
            out.append(run)
            run = []
    return [r for r in out + [run] if len(r) > 1]


@figure("g16-slin-cayley", size=(5.1, 2.25), panels=2, share=False, ratios=(1.45, 1), alt=ALT)
def cayley(a, b):
    a.view(X0 - 0.1, X1 + 0.55, -0.35, Y1 + 0.6)
    a.axes(X0, X1, 0, Y1, xlabel=r"\operatorname{Re}\sigma", ylabel=r"\operatorname{Im}\sigma", xticks=(-2, -1, 1, 2),
           yticks=(), over=0.25, zero="")
    b.view(-1.25, 1.25, -1.2, 1.3)
    b.circle((0, 0), 1, color="ink", dash="dashed", width=0.8)
    for r in RADII:
        w = r * np.exp(1j * np.linspace(0, 2 * math.pi, 721))
        for p in pieces(sigma(w)):
            a.curve(p, color="series1", width=0.9)
        b.circle((0, 0), r, color="series1", width=0.9)
    s = np.sort(np.concatenate([np.linspace(-0.999, 0.999, 401), -1 + np.geomspace(1e-3, 0.5, 200)]))
    for deg, col in ((0, "series2"), (90, "series3"), (45, "muted"), (135, "muted")):
        w = s * np.exp(1j * math.radians(deg))
        for p in pieces(sigma(w)):
            a.curve(p, color=col, width=0.9)
        e = np.exp(1j * math.radians(deg))
        b.curve([(-e.real, -e.imag), (e.real, e.imag)], color=col, width=0.9)
    a.point((0, 1), r=2.2)
    a.label((0.21, 1.39), "i", pos="center", halo=False)
    b.point((0, 0), r=2.2)
    b.label((0.345, 0.145), "0", pos="center", halo=False)
    b.text((0.93, 0.98), "$|w| < 1$", size="footnotesize")
