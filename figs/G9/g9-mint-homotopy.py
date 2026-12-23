"""G9, Chapter 3, fig:mint-homotopy. The preimage of Z under a homotopy.

The rectangle is X x [0, 1] for a circle X of length 1, cut open: its top edge and its bottom edge are glued. The set L has
three arcs from side to side, the graphs of a + (b - a) w(t) with w(t) = t^2 (3 - 2t), one arc that returns to t = 0, and
one circle. The program checks that the five components are disjoint and have eight end points.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

LONG = 2.3          # the length of the interval of t in the drawing
LEFT = [0.12, 0.32, 0.50, 0.68, 0.88]
RIGHT = [0.25, 0.50, 0.80]
T = np.linspace(0, 1, 121)
W = T * T * (3 - 2 * T)
ACROSS = [np.stack([T, a + (b - a) * W + 0.03 * np.sin(2 * math.pi * T) ** 2], axis=1)
          for a, b in ((0.12, -0.20), (0.68, 0.25), (0.88, 0.50))]
A = np.linspace(-math.pi / 2, math.pi / 2, 61)
BACK = np.stack([0.24 * np.cos(A), 0.41 + 0.09 * np.sin(A)], axis=1)
C = np.linspace(0, 2 * math.pi, 97)
RING = np.stack([0.56 + 0.10 * np.cos(C), 0.22 + 0.10 * np.sin(C)], axis=1)
PARTS = ACROSS + [BACK, RING]


def gap(p, q):
    d = p[:, None, :] - q[None, :, :]
    d[..., 0] *= LONG
    d[..., 1] = (d[..., 1] + 0.5) % 1 - 0.5
    return np.hypot(d[..., 0], d[..., 1]).min()


assert min(gap(p, q) for i, p in enumerate(PARTS) for q in PARTS[:i]) > 0.06
ENDS = [p for w in ACROSS + [BACK] for p in (w[0], w[-1])]
assert np.allclose(sorted(y % 1 for t, y in ENDS if t < 1e-9), LEFT)
assert np.allclose(sorted(y % 1 for t, y in ENDS if t > 1 - 1e-9), RIGHT) and len(ENDS) == 8


def heads(ax, p, q, size=0.055):
    p, q = np.array(p, float), np.array(q, float)
    d = (q - p) / np.linalg.norm(q - p)
    e, tip = np.array([-d[1], d[0]]), (p + q) / 2 + size * d / 2
    ax.polygon([tip, tip - size * d + 0.55 * size * e, tip - size * d - 0.55 * size * e], fill="muted", color="muted", width=0.3)


ALT = ("A rectangle with five marked points on its left side and three on its right side. Three curves go from the left to "
       "the right, and one of them leaves through the bottom edge and comes back through the top edge. A fourth curve joins "
       "two points of the left side. A closed curve lies in the middle.")


@figure("g9-mint-homotopy", size=(FULL * 0.9, 2.15), alt=ALT)
def homotopy(ax):
    ax.view(-0.32, LONG + 0.32, -0.25, 1.06)
    for y in (0, 1):
        ax.segment((0, y), (LONG, y), color="muted", width=0.6)
        heads(ax, (0, y), (LONG * 0.4, y))
    for t in (0, LONG):
        ax.segment((t, 0), (t, 1), color="series2", width=1.4)
    for w in PARTS:
        pieces, piece = [], [w[0]]
        for p, q in zip(w[:-1], w[1:]):
            if math.floor(p[1]) != math.floor(q[1]):
                s = (0 - p[1]) / (q[1] - p[1])
                x = p[0] + s * (q[0] - p[0])
                pieces.append(piece + [(x, 0.0)])
                piece = [(x, 0.0 - 1e-12)]
            piece.append(q)
        for part in pieces + [piece]:
            up = 1 if part[-1][1] < -1e-9 else 0
            ax.path([(LONG * t, y + up) for t, y in part], color="series1", width=1.4)
    for t, y in ENDS:
        ax.point((LONG * t, y % 1), color="ink", r=2.0)
    ax.label((0, 0), "t = 0", pos="below", gap=5)
    ax.label((LONG, 0), "t = 1", pos="below", gap=5)
    ax.label((-0.02, 0.5), "g_0", pos="left", color="series2", gap=5)
    ax.label((LONG + 0.02, 0.62), "g_1", pos="right", color="series2", gap=5)
    ax.label((LONG * 0.67, 0.22), "L", pos="right", color="series1", gap=3)
