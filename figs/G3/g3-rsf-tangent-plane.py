"""G3, Chapter 3, fig:rsf-tangent-plane.

The saddle z = (x^2 - y^2)/2 over the square [-1, 1]^2, the point p = x(q) with q = (0.35, 0.25), the curve
alpha(t) = x(beta(t)) with beta(t) = (0.35 + 0.6 t, 0.25 + 0.4 t - 0.5 t^2), the tangent plane p + T_pS as a
parallelogram, and the vectors x_u, x_v and alpha'(0) at p.

The plane is drawn over the saddle, which crosses it at p. The method: x(u, v) = (u, v, (u^2 - v^2)/2). The program checks that alpha'(0) = u'(0) x_u + v'(0) x_v
(eq:rsf-velocity) by central differences, and that alpha'(0), x_u and x_v are orthogonal to the normal (-u, v, 1).
"""

import math

import numpy as np

from g3kit import Scene, grid, partials
from mhb.figlib import figure


def x(u, v):
    return np.array([u, v, (u * u - v * v) / 2])


Q = (0.35, 0.25)


def beta(t):
    return (0.35 + 0.6 * t, 0.25 + 0.4 * t - 0.5 * t * t)


def alpha(t):
    return x(*beta(t))


P = x(*Q)
XU, XV = partials(x, *Q)
h = 1e-5
DA = (alpha(h) - alpha(-h)) / (2 * h)
assert np.allclose(DA, 0.6 * XU + 0.4 * XV, atol=1e-8)
NRM = np.array([-Q[0], Q[1], 1.0])
for w in (XU, XV, DA):
    assert abs(w @ NRM) < 1e-8
S = 0.55
ALT = ("A saddle-shaped surface, shaded, with a curve on it through a marked point p. A flat parallelogram touches the "
       "saddle at p. Three arrows start at p and lie in the parallelogram: x_u, x_v and the velocity of the curve.")


@figure("g3-rsf-tangent-plane", size=(3.8, 2.6), view=(-120, 38), alt=ALT)
def tangent(ax):
    s = Scene(ax)
    s.surface(grid(x, -1, 1, -1, 1, 20, 20), color="muted", edge="muted", width=0.05, k=(0.5, 0.92))
    s.curve([alpha(t) for t in np.linspace(-0.9, 0.9, 50)], color="ink", width=1.0, bias=0.06)
    s.draw()
    from mhb.figlib.tikz import tint
    corners = [P + a * XU + b * XV for a, b in ((-S, -S), (S, -S), (S, S), (-S, S))]
    ax.path(corners, color="accent", width=0.5, closed=True, fill=tint("accent", 0.55), opacity=0.55)
    ax.arrow(P, P + 0.5 * XU, color="accent", width=0.9)
    ax.arrow(P, P + 0.5 * XV, color="accent", width=0.9)
    ax.arrow(P, P + 0.8 * DA, color="ink", width=0.9)
    ax.point(P)
    ax.label(P + 0.5 * XU, r"\mathbf{x}_u", pos="below", gap=3)
    ax.label(P + 0.5 * XV, r"\mathbf{x}_v", pos="right", gap=3)
    ax.label(P + 0.62 * DA, r"\boldsymbol{\alpha}'(0)", pos="left")
    ax.label(P, r"\mathbf{p}", pos="below left")
    ax.label(alpha(-0.9), r"\boldsymbol{\alpha}", pos="left")
    ax.label(P - S * XU + S * XV, r"\mathbf{p} + T_{\mathbf{p}}S", pos="above left")
