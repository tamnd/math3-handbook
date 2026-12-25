"""G6, Chapter 4, fig:hodg-harmonic-torus. Three closed 1-forms on the square torus.

A form P dx + Q dy is drawn by arrows with the components (P, Q) on a grid of 8 x 8 points of the unit square. (a) dx.
(b) dy. (c) dx + df with f = sin(2 pi x) cos(2 pi y)/8. The program checks on a fine grid that the form in (c) has the
periods 1 and 0 of dx, that it is closed, and that its norm squared is 1 + pi^2/32.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure


def form(x, y):
    return (1 + math.pi / 4 * np.cos(2 * math.pi * x) * np.cos(2 * math.pi * y),
            -math.pi / 4 * np.sin(2 * math.pi * x) * np.sin(2 * math.pi * y))


G = np.arange(64) / 64
X, Y = np.meshgrid(G, G, indexing="ij")
P, Q = form(X, Y)
assert abs(np.mean(P ** 2 + Q ** 2) - 1 - math.pi ** 2 / 32) < 1e-12
assert np.allclose(P.mean(axis=0), 1) and np.allclose(Q.mean(axis=1), 0)
h = 1e-5
assert abs((form(0.3 + h, 0.2)[1] - form(0.3 - h, 0.2)[1]) - (form(0.3, 0.2 + h)[0] - form(0.3, 0.2 - h)[0])) < 1e-9

ALT = ("Three unit squares with arrows on a grid of eight by eight points. (a) Equal arrows to the right. (b) Equal "
       "arrows upwards. (c) Arrows to the right whose lengths and directions vary: long near the corners and the "
       "middle, short near the centres of the sides.")
FORMS = (lambda x, y: (1.0, 0.0), lambda x, y: (0.0, 1.0), form)
NAMES = ("dx", "dy", "dx + df")


@figure("g6-hodg-harmonic-torus", size=(FULL * 0.92, 1.75), panels=3, alt=ALT)
def plot(*axes):
    for ax, f, name in zip(axes, FORMS, NAMES):
        ax.polygon([(0, 0), (1, 0), (1, 1), (0, 1)], color="muted", width=0.6)
        for i in range(8):
            for j in range(8):
                x, y = (i + 0.5) / 8, (j + 0.5) / 8
                p, q = (0.031 * float(v) for v in f(x, y))
                ax.arrow((x - p, y - q), (x + p, y + q), color="accent", width=0.6)
        ax.label((0.5, 1), name, pos="above", size="footnotesize")
