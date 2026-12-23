"""G9, Chapter 3, fig:mint-projective. Curves in the projective plane, drawn in a disc.

A point [x : y : z] of the real projective plane has a unit vector with z >= 0. Its drawing is the point (x, y) of the unit
disc, and opposite points of the boundary circle are the same point. (a) The lines y = 0.3 x + 0.35 z and
y = -1.1 x + 0.1 z. (b) The line y = 0 and the push (sin s, 0.4 sin(3 s + 0.35), cos s). (c) The cubic y z^2 = x^3 and the circle
x^2 + y^2 = z^2. The program counts the common points: 1, 3 and 2.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure
from mhb.figlib.tikz import tint

S = np.linspace(-math.pi / 2, math.pi / 2, 401)


def disc(p):
    p = np.asarray(p, float)
    p = p / np.linalg.norm(p, axis=-1, keepdims=True)
    assert (p[..., 2] >= -1e-9).all()
    return p[..., :2]


def line(m, q):
    return disc(np.stack([np.sin(S), m * np.sin(S) + q * np.cos(S), np.cos(S)], axis=1))


ONE, TWO = line(0.3, 0.35), line(-1.1, 0.1)
MEET = disc(np.append(np.linalg.solve([[-0.3, 1], [1.1, 1]], [0.35, 0.1]), 1))
assert np.linalg.matrix_rank([[0.3, -1, 0.35], [-1.1, -1, 0.1]]) == 2

BENT3 = np.stack([np.sin(S), 0.4 * np.sin(3 * S + 0.35), np.cos(S)], axis=1)
BENT = disc(BENT3)
assert np.allclose(BENT[0], -BENT[-1])
ZEROS = [(k * math.pi - 0.35) / 3 for k in (-1, 0, 1)]
assert np.count_nonzero(np.diff(np.sign(BENT3[:, 1]))) == 3
THREE = [disc((math.sin(s), 0.0, math.cos(s))) for s in ZEROS]

X = np.tan(np.linspace(-math.pi / 2 + 1e-4, math.pi / 2 - 1e-4, 1601)) * 0.5
CUBIC = disc(np.stack([X, X ** 3, np.ones_like(X)], axis=1))
u = max(r.real for r in np.roots([1, 0, 1, -1]) if abs(r.imag) < 1e-9)
P = (math.sqrt(u), u * math.sqrt(u))
assert np.allclose(P, (0.8260, 0.5636), atol=1e-4) and np.isclose(P[0] ** 2 + P[1] ** 2, 1)
assert np.count_nonzero(np.diff(np.sign(X ** 2 + X ** 6 - 1))) == 2
PAIR = [disc((P[0], P[1], 1)), disc((-P[0], -P[1], 1))]


def heads(ax, deg, size=0.11):
    """An arrow head on the unit circle at the angle deg, counterclockwise."""
    t = math.radians(deg)
    n, d = np.array([math.cos(t), math.sin(t)]), np.array([-math.sin(t), math.cos(t)])
    ax.polygon([n + 0.5 * size * d, n - 0.5 * size * d + 0.55 * size * n, n - 0.5 * size * d - 0.55 * size * n], fill="muted",
               color="muted", width=0.3)


ALT = ("Three discs with arrows at opposite points of the boundary. In the first, two curves from edge to edge cross once. In the "
       "second, a wavy curve crosses a straight diameter three times. In the third, an S-shaped curve from bottom to top "
       "crosses an inner circle in two opposite points.")


@figure("g9-mint-projective", size=(FULL, 1.75), panels=3, alt=ALT)
def projective(a, b, c):
    for ax in (a, b, c):
        ax.view(-1.1, 1.1, -1.1, 1.1)
        ax.circle((0, 0), 1.0, color="muted", width=0.8, fill=tint("muted", 0.93))
        heads(ax, 118)
        heads(ax, 298)
    a.path(ONE, color="series1", width=1.4)
    a.path(TWO, color="series2", width=1.4)
    a.point(MEET, color="ink", r=2.0)
    b.segment((-1, 0), (1, 0), color="series2", width=1.4)
    b.path(BENT, color="series1", width=1.4)
    for p in THREE:
        b.point(p, color="ink", r=2.0)
    keep = [CUBIC[0]]
    for p in CUBIC:
        if np.linalg.norm(p - keep[-1]) > 0.02:
            keep.append(p)
    c.path(keep + [CUBIC[-1]], color="series1", width=1.4)
    c.circle((0, 0), math.sqrt(0.5), color="series2", width=1.4)
    for p in PAIR:
        assert np.isclose(np.hypot(*p), math.sqrt(0.5))
        c.point(p, color="ink", r=2.0)
