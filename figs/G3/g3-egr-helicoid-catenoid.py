"""G3, Chapter 7, fig:egr-helicoid-catenoid.

The surfaces x_t = cos(t) c + sin(t) h of eq:ffm-family, with the catenoid c(u, v) = (cosh v cos u, cosh v sin u, v)
and the helicoid h(u, v) = (sinh v sin u, -sinh v cos u, u), for t = 0, pi/4 and pi/2, over 0 <= u <= 2 pi and
|v| <= 1.2. The faces are coloured by K = -1/cosh^4 v: the darker the colour, the more negative K.

The method: the program computes K of each x_t at sample points from the shape operator, as
(eg - f^2)/(EG - F^2) with central differences, and checks K = -1/cosh^4 v.
"""

import math

import numpy as np

from g3kit import Scene, grid, partials
from mhb.figlib import FULL, figure
from mhb.figlib.tikz import tint

TS = [0.0, math.pi / 4, math.pi / 2]


def cat(u, v):
    return np.array([math.cosh(v) * math.cos(u), math.cosh(v) * math.sin(u), v])


def hel(u, v):
    return np.array([math.sinh(v) * math.sin(u), -math.sinh(v) * math.cos(u), u])


def member(t):
    return lambda u, v: math.cos(t) * cat(u, v) + math.sin(t) * hel(u, v)


def gauss_k(x, u, v, h=1e-4):
    xu, xv = partials(x, u, v)
    n = np.cross(xu, xv)
    n = n / np.linalg.norm(n)
    xuu = (x(u + h, v) - 2 * x(u, v) + x(u - h, v)) / h ** 2
    xvv = (x(u, v + h) - 2 * x(u, v) + x(u, v - h)) / h ** 2
    xuv = (x(u + h, v + h) - x(u + h, v - h) - x(u - h, v + h) + x(u - h, v - h)) / (4 * h * h)
    e, f, g = xuu @ n, xuv @ n, xvv @ n
    return (e * g - f * f) / ((xu @ xu) * (xv @ xv) - (xu @ xv) ** 2)


def k_exact(v):
    return -1 / math.cosh(v) ** 4


for t in TS:
    for u, v in ((0.3, -1.0), (2.0, 0.4), (4.5, 1.1)):
        assert abs(gauss_k(member(t), u, v) - k_exact(v)) < 1e-5
ALT = ("Three surfaces in a row: a catenoid, a waisted tube around a vertical axis; the same surface opened along a "
       "cut and half twisted; and one turn of a helicoid, a spiral ramp. On all three the colour is darkest along "
       "the middle line v = 0 and fades toward the two edges.")


def coloured(s, x, nu, nv, v0, v1):
    P = grid(x, 0, 2 * math.pi, v0, v1, nu, nv)
    vs = np.linspace(v0, v1, nv + 1)
    for i in range(nu):
        for j in range(nv):
            q = np.array([P[i, j], P[i + 1, j], P[i + 1, j + 1], P[i, j + 1]])
            nn = np.cross(q[2] - q[0], q[3] - q[1])
            shade = abs(nn @ s.light) / np.linalg.norm(nn)
            depth = -k_exact((vs[j] + vs[j + 1]) / 2)
            fill = tint("accent", max(0.08, 0.92 - 0.6 * depth - 0.2 * (1 - shade)))
            s.items.append((s.depth(q.mean(axis=0)), "face", (q, fill, fill, 0.05, None)))


@figure("g3-egr-helicoid-catenoid", size=(FULL, 2.3), panels=3, share=False, view=(-60, 15), alt=ALT)
def family(*axs):
    for ax, t in zip(axs, TS):
        s = Scene(ax)
        coloured(s, member(t), 30, 8, -1.2, 1.2)
        s.draw()
