"""G9, Chapter 5, fig:tubn-shrink. The curves G_t(u) = t k(u/t) for t = 1, 1/2, 1/4 and the line G_0.

The knotted part of k is the trefoil (sin s + 2 sin 2s, cos s - 2 cos 2s, -sin 3s) without its lowest arc, joined to the
x-axis by two smooth arcs and scaled into the unit ball. The program finds the crossings of the drawing, checks that there
are three and that over and under alternate, and leaves a gap in the lower strand.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

A0 = math.pi + math.acos((1 + math.sqrt(129)) / 16)            # the tangent of the trefoil is upright here
S = np.linspace(A0, 4 * math.pi - A0, 361)
BODY = np.stack([np.sin(S) + 2 * np.sin(2 * S), np.cos(S) - 2 * np.cos(2 * S), -np.sin(3 * S)], axis=1)
assert abs(np.cos(A0) + 4 * np.cos(2 * A0)) < 1e-12 and np.allclose(BODY[0, 0], -BODY[-1, 0])
FLOOR, SIZE = -2.25, 5.0


def join(p, q):
    """The arc from the point p, upright, to the point q, level."""
    s = np.linspace(0, 1, 25)[:, None]
    c1, c2 = p + (0, -0.75), q - (0.95 * np.sign(q[0]), 0)
    return (1 - s) ** 3 * p + 3 * (1 - s) ** 2 * s * c1 + 3 * (1 - s) * s ** 2 * c2 + s ** 3 * q


RIGHT = join(BODY[0, :2], np.array([math.copysign(2.7, BODY[0, 0]), FLOOR]))
LEFT = join(BODY[-1, :2], np.array([math.copysign(2.7, BODY[-1, 0]), FLOOR]))
FLAT = np.concatenate([RIGHT[::-1][:-1], BODY[:, :2], LEFT[1:]])
HEIGHT = np.concatenate([np.zeros(24), BODY[:, 2], np.zeros(24)])
K = (FLAT - (0, FLOOR)) / SIZE
assert np.linalg.norm(K, axis=1).max() < 0.95

CROSS = []
for i in range(len(K) - 1):
    for j in range(i + 2, len(K) - 1):
        m = np.array([K[i + 1] - K[i], K[j] - K[j + 1]]).T
        if abs(np.linalg.det(m)) > 1e-14:
            s, t = np.linalg.solve(m, K[j] - K[i])
            if 0 <= s < 1 and 0 <= t < 1:
                CROSS.append((i, j))
assert len(CROSS) == 3
ORDER = sorted([(i, HEIGHT[i] > HEIGHT[j]) for i, j in CROSS] + [(j, HEIGHT[j] > HEIGHT[i]) for i, j in CROSS])
assert all(p[1] != q[1] for p, q in zip(ORDER, ORDER[1:]))
UNDER = [i for i, over in ORDER if not over]
ARC = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(K, axis=0), axis=1))])

ALT = ("Four panels with a line that has a knot in the middle, inside a dashed circle. From panel to panel the knot and the "
       "circle get smaller by a factor of two. In the last panel there is a straight line with one marked point.")


@figure("g9-tubn-shrink", size=(FULL, 1.35), panels=4, alt=ALT)
def shrink(*axes):
    for ax, t in zip(axes, (1, 0.5, 0.25, 0)):
        ax.view(-1.25, 1.25, -1.1, 1.1)
        if t == 0:
            ax.path([(-1.25, 0), (1.25, 0)], color="series1", width=1.3)
            ax.point((0, 0), color="ink", r=1.8)
            continue
        ax.circle((0, 0), t, color="muted", width=0.6, dash="dashed")
        keep = np.ones(len(K), bool)
        for i in UNDER:
            keep &= np.abs(ARC - ARC[i]) > 0.05 + 0.012 / t
        ends = np.sign(K[0, 0]) * 1.25
        start = 0
        pieces = []
        for i in range(1, len(K) + 1):
            if i == len(K) or keep[i] != keep[start]:
                if keep[start]:
                    pieces.append(t * K[start:i])
                start = i
        assert len(pieces) == 4
        pieces[0] = np.concatenate([[(ends, 0)], pieces[0]])
        pieces[-1] = np.concatenate([pieces[-1], [(-ends, 0)]])
        for p in pieces:
            ax.path(p, color="series1", width=(1.3, 1.1, 0.8)[(1, 0.5, 0.25).index(t)])
