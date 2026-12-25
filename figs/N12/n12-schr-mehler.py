"""N12, Chapter 10, fig:schr-mehler. Mehler's kernel as a surface.

K_t(x, y) = (2 pi sinh 2t)^(-1/2) exp(-((x^2 + y^2) cosh 2t - 2xy)/(2 sinh 2t)) over [-3, 3]^2, at t = 0.1 and at
t = 1, at one vertical scale (height times 2.5), seen by an orthographic camera and drawn as a mesh of quadrilaterals
from back to front, each filled white so that it hides the mesh behind it. The program checks the kernel against the
series sum_n e^(-(2n+1)t) phi_n(x) phi_n(y), that it maps phi_0 to e^(-t) phi_0, and the height 0.2095 of the bump
at t = 1.
"""

import math

import numpy as np

from mhb.figlib import FULL, Camera, figure, tint


def kernel(t, x, y):
    s, c = math.sinh(2 * t), math.cosh(2 * t)
    return np.exp(-((x * x + y * y) * c - 2 * x * y) / (2 * s)) / math.sqrt(2 * math.pi * s)


def hermite_functions(n, x):
    out = [math.pi ** -0.25 * np.exp(-x * x / 2), math.sqrt(2) * x * math.pi ** -0.25 * np.exp(-x * x / 2)]
    for k in range(1, n - 1):
        out.append(math.sqrt(2 / (k + 1)) * x * out[k] - math.sqrt(k / (k + 1)) * out[k - 1])
    return out


PTS = np.array([-2.0, -0.7, 0.0, 0.4, 1.5])
PHI = hermite_functions(260, PTS)
for t in (0.1, 1.0):
    series = sum(math.exp(-(2 * n + 1) * t) * np.outer(PHI[n], PHI[n]) for n in range(260))
    assert np.max(np.abs(series - kernel(t, PTS[:, None], PTS[None, :]))) < 1e-9
    Y = np.linspace(-12, 12, 24001)
    for x in PTS:
        img = np.sum(kernel(t, x, Y) * math.pi ** -0.25 * np.exp(-Y * Y / 2)) * (Y[1] - Y[0])
        assert abs(img - math.exp(-t) * math.pi ** -0.25 * math.exp(-x * x / 2)) < 1e-10
assert abs(kernel(1.0, 0.0, 0.0) - 0.2095) < 1e-4

ALT = ("Two surfaces over the square from -3 to 3 in x and y, drawn as grey meshes in perspective, shaded blue where "
       "they are high. Left, t = 0.1: a narrow ridge along the diagonal x = y, highest near the centre and lower "
       "towards the corners. Right, t = 1: a low round bump in the middle, about a quarter as high as the ridge.")

CAM = Camera(-60.0, 28.0)
ZS = 2.5


def surface(c, t, m):
    g = np.linspace(-3, 3, m + 1)
    z = ZS * kernel(t, g[:, None], g[None, :])
    quads = []
    for i in range(m):
        for j in range(m):
            p = [(g[i], g[j], z[i, j]), (g[i + 1], g[j], z[i + 1, j]), (g[i + 1], g[j + 1], z[i + 1, j + 1]),
                 (g[i], g[j + 1], z[i, j + 1])]
            ctr = np.mean(np.array(p), axis=0)
            quads.append((float(CAM.depth(ctr)), p, float(np.mean([q[2] for q in p]))))
    quads.sort(key=lambda q: q[0])
    box = [CAM.project(q) for _, qs, _ in quads for q in qs]
    xs = [float(q[0]) for q in box]
    ys = [float(q[1]) for q in box]
    c.view(min(xs) - 0.3, max(xs) + 0.3, min(ys) - 0.4, max(ys) + 0.05)
    for a0, a1 in (((-3, -3, 0), (3, -3, 0)), ((3, -3, 0), (3, 3, 0))):
        c.segment(tuple(CAM.project(a0)), tuple(CAM.project(a1)), color="ink", width=0.4)
    c.label(tuple(CAM.project((0, -3, 0))), "x", pos="below left", size="scriptsize")
    c.label(tuple(CAM.project((3, 0, 0))), "y", pos="below right", size="scriptsize")
    for _, p, h in quads:
        k = 0.95 - 0.5 * min(h / (ZS * 0.9), 1.0)
        c.polygon([tuple(CAM.project(q)) for q in p], fill=tint("series1", k), color="muted", width=0.15)


@figure("n12-schr-mehler", size=(FULL, 2.3), panels=2, aspect="equal", share=True, alt=ALT)
def mehler(a, b):
    surface(a, 0.1, 40)
    surface(b, 1.0, 24)
    a.caption = r"$t = 0.1$"
    b.caption = r"$t = 1$"
