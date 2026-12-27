"""N15, Chapter 10, fig:stei-iteration. The errors of the iteration for two matrices, on a logarithmic scale.

The errors on the circle are computed here again with 64 points. Those on the rectangles are the values of the Go tests.
"""

import numpy as np

from mhb.figlib import WIDE, figure

N = 64
Z = np.exp(2j * np.pi * np.arange(N) / N)
E = np.eye(2)


def size(m):
    return max(np.linalg.norm(x, 2) for x in m)


def step(m):
    c = np.fft.fft(m - E, axis=0) / N
    k = np.arange(N)
    low = np.where((k < N // 2)[:, None, None], c, 0)
    up = np.fft.ifft(low * N, axis=0)
    down = m - E - up
    return np.linalg.inv(E + up) @ m @ np.linalg.inv(E + down)


M = E + (Z[:, None, None] * np.array([[0, 1], [1, 0]]) + np.conj(Z)[:, None, None] * np.diag([1, -1])) / 5
CIRCLE = []
for _ in range(4):
    CIRCLE.append(size(M - E))
    M = step(M)
assert np.allclose(CIRCLE, [0.4, 0.0557, 0.000438, 2.86e-8], rtol=0.01)
BOXES = [0.634, 0.0242, 6.40e-5, 2.76e-10]

W, H = 3.6, 3.0
ALT = ("A chart with k = 0, 1, 2, 3 across and the error from 10 to the minus 10 to 1 upward on a logarithmic scale. "
       "Filled dots for the circle and rings for the rectangles go down, and each step down is about twice as long as "
       "the one before. At k = 3 the error is about 10 to the minus 8 for the circle and 10 to the minus 10 for the "
       "rectangles.")


def pt(k, e):
    return (W * k / 3, H * (1 + np.log10(e) / 10))


@figure("n15-stei-iteration", size=(WIDE, 2.5), alt=ALT)
def draw(a):
    a.view(-0.75, 5.5, -0.55, 3.4)
    a.path([(0, 0), (W + 0.4, 0)], width=0.6, arrow="->")
    a.path([(0, 0), (0, H + 0.3)], width=0.6, arrow="->")
    a.label((W + 0.4, 0), "k", pos="right", gap=2)
    for k in range(4):
        a.tick((W * k / 3, 0), (0, 1))
        a.label((W * k / 3, 0), str(k), pos="below", size="footnotesize")
    for n in (0, 2, 4, 6, 8, 10):
        y = H * (1 - n / 10)
        a.tick((0, y), (1, 0))
        a.label((0, y), "1" if n == 0 else f"10^{{-{n}}}", pos="left", size="footnotesize")
    a.path([pt(k, e) for k, e in enumerate(BOXES)], color="ink", width=0.8, dash="dashed")
    a.path([pt(k, e) for k, e in enumerate(CIRCLE)], color="accent", width=1.0)
    for k, e in enumerate(BOXES):
        a.point(pt(k, e), color="ink", hollow=True, r=2.4)
    for k, e in enumerate(CIRCLE):
        a.point(pt(k, e), color="accent", r=2.4)
    a.text(pt(3, CIRCLE[3]), "circle", pos="right", color="accent", gap=6, size="footnotesize")
    a.text((pt(3, BOXES[3])[0], pt(3, BOXES[3])[1] + 0.06), "rectangles", pos="right", gap=6, size="footnotesize")
