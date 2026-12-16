"""N4, Chapter 4, fig:dep-liouville. A disc carried by the flow of the pendulum, without and with friction.

(a) x' = v, v' = -sin x, a field of divergence 0. (b) x' = v, v' = -sin x - 0.4 v, of divergence -0.4. In both
panels the disc of radius 0.4 about (0, 1.5) is drawn at the times 0, 1.5, 3 and 4.5. The program moves 800
points of its edge by rk4 (100 steps per unit of time) and computes the areas of the images by the shoelace
formula. Liouville's formula says that the area is pi 0.4^2 = 0.503 at each time in (a), and 0.503 e^{-0.4 t} in
(b): 0.276, 0.151 and 0.083 at the times 1.5, 3 and 4.5. The program checks these to 0.5 percent. The grey curves
are level curves of the energy v^2/2 - cos x, which the orbits of (a) follow.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure, style
from n4kit import rk4

R, C0 = 0.4, np.array([0.0, 1.5])
TIMES = [0.0, 1.5, 3.0, 4.5]
TH = np.linspace(0, 2 * math.pi, 800, endpoint=False)
DISC = C0 + R * np.column_stack([np.cos(TH), np.sin(TH)])


def field(c):
    def f(t, X):
        out = np.empty_like(X)
        out[0::2] = X[1::2]
        out[1::2] = -np.sin(X[0::2]) - c * X[1::2]
        return out
    return f


def area(P):
    x, y = P[:, 0], P[:, 1]
    return 0.5 * abs(float(np.dot(x, np.roll(y, -1)) - np.dot(y, np.roll(x, -1))))


def images(c):
    _, xs = rk4(field(c), DISC.ravel(), 0.0, TIMES[-1], 450)
    return [xs[int(round(t * 100))].reshape(-1, 2) for t in TIMES]


IMG = {c: images(c) for c in (0.0, 0.4)}
A0 = math.pi * R * R
for t, P in zip(TIMES, IMG[0.0]):
    assert abs(area(P) / A0 - 1) < 5e-3, (t, area(P))
for t, P in zip(TIMES, IMG[0.4]):
    assert abs(area(P) / (A0 * math.exp(-0.4 * t)) - 1) < 5e-3, (t, area(P))
assert [round(A0 * math.exp(-0.4 * t), 3) for t in TIMES[1:]] == [0.276, 0.151, 0.083]

ALT = ("Two panels in the plane of x and v. Left: a disc at the top and three later images of it, which move to "
       "the right and down around the origin and get longer and thinner, as if smeared along the grey level "
       "curves of the energy. Right: the same disc with friction; its images spiral inward toward the origin and "
       "get smaller.")
H_IN = 2.5
BOX = (-3.0, 3.1, -2.25, 2.25)


def levels(c):
    for e in (-0.5, 0.0, 0.5, 1.0):
        th = np.linspace(-2.85, 2.85, 721)
        v2 = 2 * (e + np.cos(th))
        for s in (1, -1):
            pts = [(float(x), s * math.sqrt(max(w, 0.0))) for x, w in zip(th, v2) if w >= 0]
            if len(pts) > 1:
                c.path(pts, color="light", width=style.CTRL)


@figure("n4-dep-liouville", size=(FULL, H_IN), panels=2, aspect="equal", alt=ALT)
def liouville(a, b):
    for c, k, cap in ((a, 0.0, r"$v' = -\sin x$, area constant"),
                      (b, 0.4, r"$v' = -\sin x - 0.4v$, area $\times e^{-0.4t}$")):
        c.view(*BOX)
        c.axes(-2.85, 2.8, -2.05, 2.0, xlabel="x", ylabel="v", xticks=(), yticks=(), zero="")
        if k == 0.0:
            levels(c)
        for t, P in zip(TIMES, IMG[k]):
            c.region([tuple(map(float, p)) for p in P], color="accent", edge="accent", width=style.CTRL)
            m = P.mean(axis=0)
            if area(P) > 0.1:
                c.label(tuple(map(float, m)), rf"{t:g}", pos="center", size="scriptsize", halo=True)
            else:
                c.label((float(P[:, 0].min()), float(m[1])), rf"{t:g}", pos="left", size="scriptsize")
        c.caption = cap
