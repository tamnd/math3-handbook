"""G6, Chapter 9, fig:unfm-pick. The Schwarz-Pick lemma for f(z) = z^2 on the unit disc.

(a) The points z = 0.2 + 0.3i and w = -0.5 + 0.4i and the hyperbolic segment between them, the image of a segment [0, r] under an
automorphism of the disc. (b) The images z^2 = -0.05 + 0.12i and w^2 = 0.09 - 0.4i, the hyperbolic segment between them (solid), and the
image of the segment of (a) under f (dashed). The program checks d(z, w) = 1.744 and d(z^2, w^2) = 1.130, that the solid curves have
these lengths, and that the length of the dashed curve lies between 1.130 and 1.744.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

Z, W = 0.2 + 0.3j, -0.5 + 0.4j


def dist(z, w):
    return 2 * math.atanh(abs((z - w) / (1 - w.conjugate() * z)))


def segment(z, w, n=400):
    u = (w - z) / (1 - z.conjugate() * w)
    return [(t * u + z) / (1 + z.conjugate() * t * u) for t in np.linspace(0, 1, n + 1)]


def length(q):
    return sum(2 * abs(b - a) / (1 - abs((a + b) / 2) ** 2) for a, b in zip(q, q[1:]))


G = segment(Z, W)
S = segment(Z * Z, W * W)
F = [z * z for z in G]
assert abs(G[-1] - W) < 1e-12 and abs(S[-1] - W * W) < 1e-12
assert round(dist(Z, W), 3) == 1.744 and round(dist(Z * Z, W * W), 3) == 1.130
assert abs(length(G) - dist(Z, W)) < 1e-4 and abs(length(S) - dist(Z * Z, W * W)) < 1e-4
assert 1.131 < length(F) < 1.743
assert abs(Z * Z - (-0.05 + 0.12j)) < 1e-12 and abs(W * W - (0.09 - 0.4j)) < 1e-12

ALT = ("Two unit discs. (a) The points z on the right and w on the left in the upper half, joined by a slightly bent solid curve. "
       "(b) The points f(z) near the centre and f(w) below it, joined by an almost straight solid curve. A dashed curve between the "
       "same points makes a detour to the left.")


def xy(z):
    return (z.real, z.imag)


@figure("g6-unfm-pick", size=(FULL * 0.95, 2.2), panels=2, alt=ALT)
def plot(a, b):
    for c in (a, b):
        c.circle((0, 0), 1, color="ink", width=1.0)
    a.point((0, 0), r=1.2, color="muted")
    a.label((0, 0), "0", pos="below", size="footnotesize", color="muted")
    a.path([xy(z) for z in G], color="series1", width=1.2)
    b.path([xy(z) for z in S], color="series1", width=1.2)
    b.path([xy(z) for z in F], color="series2", width=1.0, dash="dashed")
    for c, p, t, pos in ((a, Z, "z", "right"), (a, W, "w", "left"), (b, Z * Z, "f(z)", "above"), (b, W * W, "f(w)", "right")):
        c.point(xy(p), r=1.8)
        c.label(xy(p), t, pos=pos, size="footnotesize", gap=4)
