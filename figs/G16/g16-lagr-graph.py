"""G16, Chapter 4, fig:lagr-graph. A map near the identity as a graph over the diagonal, and as a closed form.

M is drawn as the segment [0, 1] and psi(x) = x + 0.06 cos 3 pi x. The straight picture has the coordinates (x + y) /
2 and 5 (y - x). The program asserts that psi increases, that the graph over the diagonal is the graph of one
function, and that the three fixed points are its zeros.
"""

import math

import numpy as np

from mhb.figlib import figure, style

X = np.linspace(0, 1, 301)


def psi(x):
    return x + 0.06 * np.cos(3 * math.pi * np.asarray(x))


def straight(x, y):
    return np.stack([(x + y) / 2, 5 * (y - x)], axis=-1)


FIX = np.array([1 / 6, 1 / 2, 5 / 6])
G = straight(X, psi(X))
assert np.all(np.diff(psi(X)) > 0) and np.all(np.diff(G[:, 0]) > 0)
assert np.allclose(psi(FIX), FIX) and np.allclose(straight(FIX, psi(FIX))[:, 1], 0)
off = np.abs(G[:, 1]) > 1e-9
assert np.count_nonzero(np.diff(np.sign(G[off, 1]))) == 3
assert psi(X).min() >= 0 and psi(X).max() <= 1

ALT = ("On the left a square with its diagonal from the lower left corner to the upper right corner. A blue curve "
       "runs near the diagonal and crosses it at three marked points. On the right a horizontal line. A blue curve"
       " starts above it, crosses it at three marked points and ends below it.")


@figure("g16-lagr-graph", size=(5.0, 2.35), panels=2, alt=ALT)
def graph(a, b):
    a.polygon([(0, 0), (1, 0), (1, 1), (0, 1)], color="ink", width=style.VECTOR)
    a.segment((0, 0), (1, 1), color="ink", width=1.0)
    a.path(np.stack([X, psi(X)], axis=1), color="series1", width=1.4)
    b.segment((0, 0), (1, 0), color="ink", width=1.0)
    b.path(G, color="series1", width=1.4)
    for x in FIX:
        a.point((x, x), r=2.1)
        b.point((x, 0), r=2.1)
    a.label((0.5, 0), "M", pos="below")
    a.label((0, 0.5), "M", pos="left")
    a.label((0.72, 0.72), r"\Delta", pos="below right")
    a.label((0.36, float(psi(0.36))), r"\operatorname{graph}\psi", pos="below right", color="series1",
            size="footnotesize")
    b.label((0.97, 0), "M", pos="above")
    b.label((0.08, 0.27), r"\alpha", pos="above right", color="series1")
    b.view(-0.05, 1.05, -0.55, 0.62)
    a.caption = r"the graph of $\psi$ in $M \times M$"
    b.caption = r"the graph of $\alpha$ in $T^*M$"
