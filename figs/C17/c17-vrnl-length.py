"""C17, Chapter 6, fig:vrnl-length. A path of finite length beside a gradient curve of infinite length.

Left: the projected gradient steps x_{k+1} = P(x_k - gamma A^T (A x_k - b)) for the data of examples/C17/variational,
with P the projection onto the vectors with at most 2 nonzero entries (ties to the lower index), gamma = 0.9/L and
200 steps from 0. The program checks the limit (0, 0.975470, -1.048294, 0), the length 1.433667, and that x_1 and x_4
vanish along the path, so that the coordinates x_2, x_3 show the whole path. Right: the curve r^2 = 1 - 1/theta, that
is theta = 1/(1 - r^2), on the hat of Absil, Mahony and Andrews, from theta = 1 to theta = 8 pi, and the unit circle.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

A = np.array([[1, 0.2, 0, 0.5], [0, 1, 0.3, -0.4], [0.4, 0, 1, 0.6]])
B = np.array([1, 0.5, -1])
L = float(np.linalg.eigvalsh(A.T @ A).max())
GAMMA = 0.9 / L


def project(z, s=2):
    idx = sorted(range(len(z)), key=lambda i: -abs(z[i]))      # stable: ties keep the lower index
    p = np.zeros_like(z)
    p[idx[:s]] = z[idx[:s]]
    return p


xs = [np.zeros(4)]
for _ in range(200):
    x = xs[-1]
    xs.append(project(x - GAMMA * A.T @ (A @ x - B)))
XS = np.array(xs)
LENGTH = float(np.sum(np.linalg.norm(np.diff(XS, axis=0), axis=1)))
assert abs(L - 2.1168) < 1e-4
assert np.linalg.norm(XS[-1] - np.array([0, 0.975470, -1.048294, 0])) < 1e-6
assert abs(LENGTH - 1.433667) < 1e-6
assert np.all(XS[:, 0] == 0) and np.all(XS[:, 3] == 0)
PATH = [(float(p[1]), float(p[2])) for p in XS]
SHOWN = [k for k in range(len(PATH)) if k < 12 or k == len(PATH) - 1]

TH = np.linspace(1.0, 8 * math.pi, 4000)
RR = np.sqrt(1 - 1 / TH)
assert np.all(np.diff(RR) > 0) and RR[-1] < 1
SPIRAL = list(zip(RR * np.cos(TH), RR * np.sin(TH)))

ALT = ("Two panels. Left: a short broken path of marked points that starts at the origin and runs down and to the "
       "right, with steps that shrink fast, to a last point near (1, -1). Right: a curve that starts at the centre "
       "of a dashed unit circle and winds outward around it many times, its turns crowding toward the circle.")


@figure("c17-vrnl-length", size=(FULL, 2.4), panels=2, share=False, alt=ALT)
def length(left, right):
    left.view(-0.25, 1.55, -1.4, 0.3)
    left.axes(-0.1, 1.35, -1.25, 0.1, xlabel="x_2", ylabel="x_3", xticks=[1], yticks=[-1], over=0.0, zero="")
    left.polyline(PATH, color="accent", width=1.0)
    for k in SHOWN:
        left.point(PATH[k], r=1.2, color="accent")
    left.label(PATH[0], "x_0", pos="above right", size="footnotesize", gap=3)
    left.label(PATH[-1], r"\tilde x", pos="right", size="footnotesize", gap=3)
    left.caption = "finite length"
    right.view(-1.2, 1.2, -1.2, 1.2)
    right.circle((0, 0), 1.0, color="muted", dash="dashed", width=0.6)
    right.curve(SPIRAL, color="accent", width=0.8)
    right.point((0, 0), r=1.3)
    right.caption = "infinite length"
