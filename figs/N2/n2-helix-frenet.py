"""N2, Chapter 3, fig:cur-helix-frenet.

Two turns of the helix gamma(t) = (cos t, sin t, 0.25 t), 0 <= t <= 4 pi, with its Frenet frame T, N, B at
t = 0.6, 5.9 and 11.2, each vector drawn with length 0.7, and the axis of the helix dashed.

The method: with r = 1, c = 0.25 and w = sqrt(r^2 + c^2), T = (-sin t, cos t, c)/w, N = (-cos t, -sin t, 0) and
B = (c sin t, -c cos t, 1)/w. The program checks that each frame is orthonormal with B = T x N, and checks T and N
against difference quotients of the curve.
"""

import math

import numpy as np

from mhb.figlib import figure

C = 0.25
W = math.hypot(1, C)


def gamma(t):
    return np.array([math.cos(t), math.sin(t), C * t])


def frame(t):
    T = np.array([-math.sin(t), math.cos(t), C]) / W
    N = np.array([-math.cos(t), -math.sin(t), 0.0])
    B = np.array([C * math.sin(t), -C * math.cos(t), 1.0]) / W
    return T, N, B


TIMES = (0.6, 5.9, 11.2)
for t in TIMES:
    T, N, B = frame(t)
    M = np.array([T, N, B])
    assert np.allclose(M @ M.T, np.eye(3)) and np.allclose(np.cross(T, N), B)
    h = 1e-5
    d1 = (gamma(t + h) - gamma(t - h)) / (2 * h)
    d2 = (gamma(t + h) - 2 * gamma(t) + gamma(t - h)) / h ** 2
    assert np.allclose(d1 / np.linalg.norm(d1), T, atol=1e-6)
    acc = d2 - np.dot(d2, T) * T
    assert np.allclose(acc / np.linalg.norm(acc), N, atol=1e-4)
CURVE = [gamma(t) for t in np.linspace(0, 4 * math.pi, 400)]
L = 0.7
ALT = ("A helix of two turns around a vertical dashed axis, seen from the side and a little above. At three points "
       "of the helix three arrows start: the tangent T along the curve, the principal normal N pointing "
       "horizontally toward the axis, and the binormal B pointing almost straight up, tilted slightly. The three "
       "arrows at each point are at right angles to each other.")


@figure("n2-helix-frenet", size=(3.4, 3.5), view=(-35, 25), alt=ALT)
def helix(c):
    c.segment3((0, 0, -0.2), (0, 0, C * 4 * math.pi + 0.4), color="muted", width=0.6, dash="dashed")
    c.path(CURVE, color="ink", width=1.0)
    for i, t in enumerate(TIMES):
        p = gamma(t)
        T, N, B = frame(t)
        lab = i == 2
        c.arrow3(p, p + L * T, color="series1", width=1.0, label=r"\mathbf{T}" if lab else None)
        c.arrow3(p, p + L * N, color="series2", width=1.0, label=r"\mathbf{N}" if lab else None)
        c.arrow3(p, p + L * B, color="series3", width=1.0, label=r"\mathbf{B}" if lab else None)
        c.point(p, r=1.4)
