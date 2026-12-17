"""G3, Chapter 7, fig:egr-same-k.

Left: the surface z = log r with the chart x(u, v) = (u cos v, u sin v, log u). Right: the helicoid
y(u, v) = (u cos v, u sin v, v). Both over 0.3 <= u <= 2 and 0 <= v <= 2 pi, coloured by K = -1/(1 + u^2)^2 (the
darker the colour, the more negative K). The thick curve is v = 0 for 0.3 <= u <= 2: its length is 1.7 on the
helicoid and the integral of sqrt(1 + 1/u^2) du, about 2.63, on the left surface.

The method: the program computes K of both charts at sample points from the shape operator by central differences,
checks K = -1/(1 + u^2)^2 (prop:egr-same-k-not-isometric), and sums chords for the two lengths.
"""

import math

import numpy as np

from g3kit import Scene, grid, partials
from mhb.figlib import FULL, figure
from mhb.figlib.space import Camera
from mhb.figlib.tikz import tint

U0, U1 = 0.3, 2.0


def logr(u, v):
    return np.array([u * math.cos(v), u * math.sin(v), math.log(u)])


def helicoid(u, v):
    return np.array([u * math.cos(v), u * math.sin(v), v])


def gauss_k(x, u, v, h=1e-4):
    xu, xv = partials(x, u, v)
    n = np.cross(xu, xv)
    n = n / np.linalg.norm(n)
    xuu = (x(u + h, v) - 2 * x(u, v) + x(u - h, v)) / h ** 2
    xvv = (x(u, v + h) - 2 * x(u, v) + x(u, v - h)) / h ** 2
    xuv = (x(u + h, v + h) - x(u + h, v - h) - x(u - h, v + h) + x(u - h, v - h)) / (4 * h * h)
    e, f, g = xuu @ n, xuv @ n, xvv @ n
    return (e * g - f * f) / ((xu @ xu) * (xv @ xv) - (xu @ xv) ** 2)


def k_exact(u):
    return -1 / (1 + u * u) ** 2


for x in (logr, helicoid):
    for u, v in ((0.4, 0.2), (1.0, 2.0), (1.8, 5.0)):
        assert abs(gauss_k(x, u, v) - k_exact(u)) < 1e-5
us = np.linspace(U0, U1, 20001)


def length(x):
    pts = np.array([x(u, 0.0) for u in us])
    return float(np.linalg.norm(pts[1:] - pts[:-1], axis=1).sum())


assert abs(length(helicoid) - 1.7) < 1e-9 and abs(length(logr) - 2.63) < 5e-3
ALT = ("Two surfaces side by side. Left: a funnel that narrows downward, made of circles that rise as they widen. "
       "Right: a spiral ramp around a vertical axis. On both the colour is darkest near the axis and fades outward, "
       "and a thick curve runs from the inner edge to the outer edge.")


def coloured(s, x, nu, nv):
    P = grid(x, U0, U1, 0, 2 * math.pi, nu, nv)
    us = np.linspace(U0, U1, nu + 1)
    for i in range(nu):
        for j in range(nv):
            q = np.array([P[i, j], P[i + 1, j], P[i + 1, j + 1], P[i, j + 1]])
            nn = np.cross(q[2] - q[0], q[3] - q[1])
            shade = abs(nn @ s.light) / np.linalg.norm(nn)
            depth = -k_exact((us[i] + us[i + 1]) / 2) / -k_exact(U0)
            fill = tint("accent", max(0.08, 0.92 - 0.6 * depth - 0.2 * (1 - shade)))
            s.items.append((s.depth(q.mean(axis=0)), "face", (q, fill, fill, 0.05, None)))
    s.curve([x(u, 0.0) for u in np.linspace(U0, U1, 30)], color="ink", width=1.4, bias=0.1)


@figure("g3-egr-same-k", size=(FULL, 2.3), panels=2, share=False, view=(-55, 40), alt=ALT)
def same_k(a, b):
    b.camera = Camera(-55, 18)
    for ax, x in ((a, logr), (b, helicoid)):
        s = Scene(ax)
        coloured(s, x, 9, 36)
        s.draw()
