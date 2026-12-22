"""G8, Chapter 5, fig:jac-variation.

The surface z = (x^2 - y^2)/4 for |x| <= 1.7, |y| <= 1.3. The curve sigma is the geodesic from A = (-1.45, -0.15) with a velocity of
length 1 that is orthogonal to gamma. The family is f(s, t) = the geodesic from sigma(s) with the velocity W(s), the transport of
gamma'(0) + s J'(0) along sigma, for s = -0.6, -0.4, ..., 0.6 and 0 <= t <= 2.9, with |gamma'| = 1 and J'(0) = -0.45 J(0). The
arrows are J(t) = d/ds f(0, t), times 0.4, at t = 0, 0.29 k.

The program computes J by differences in s. It checks that J is orthogonal to gamma', and that |J| solves f'' + Kf = 0 with
f(0) = 1, f'(0) = -0.45 and the curvature K = -(1/4)/(1 + (x^2 + y^2)/4)^2 of the surface.
"""

import math

import numpy as np

from g8lcckit import Scene, transport
from g8rgeokit import Graph, frame, geodesic
from mhb.figlib import FULL, figure

S = Graph(lambda x, y: (x / 2, -y / 2), lambda x, y: (0.5, 0.0, -0.5))
T, N, B = 2.9, 400, -0.45


def lift(x, y):
    return np.array([x, y, (x * x - y * y) / 4])


def unit(p):
    n = S.grad(p)
    return n / np.linalg.norm(n)


A = lift(-1.45, -0.15)
V0, U0 = frame(S, A, (1.0, 0.06, 0.0))


def member(s, n=N):
    """The points of the geodesic t -> f(s, t)."""
    m = 100
    path = geodesic(S, A, math.copysign(1, s) * U0, abs(s), 2 * m)[0] if s else np.array([A] * (2 * m + 1))
    along = lambda t: unit(path[0] + 0 * path[0]) if s == 0 else unit(at(path, t / abs(s)))
    v = V0 if s == 0 else transport(along, V0, 0.0, abs(s), 200)[-1]
    w = U0 if s == 0 else transport(along, U0, 0.0, abs(s), 200)[-1]
    return geodesic(S, path[-1], v + s * B * w, T, n)[0]


def at(path, u):
    """The point of the path at the part u of its length, also a little outside of [0, 1], by quadratic interpolation."""
    k = u * (len(path) - 1)
    i = min(max(int(round(k)), 1), len(path) - 2)
    d = k - i
    return path[i] + d * (path[i + 1] - path[i - 1]) / 2 + d * d * (path[i + 1] - 2 * path[i] + path[i - 1]) / 2


G, VG = geodesic(S, A, V0, T, N)
H = 1e-2
J = (member(H) - member(-H)) / (2 * H)
f, g, dt = 1.0, B, T / N


def K(p):
    return -0.25 / (1 + (p[0] ** 2 + p[1] ** 2) / 4) ** 2


for i in range(0, N, 2):
    assert abs(J[i] @ VG[i]) < 2e-3 and abs(np.linalg.norm(J[i]) - f) < 2e-3, (i, J[i] @ VG[i], np.linalg.norm(J[i]), f)
    k0, k1, k2, h = K(G[i]), K(G[i + 1]), K(G[i + 2]), 2 * dt
    a1, b1 = g, -k0 * f
    a2, b2 = g + h / 2 * b1, -k1 * (f + h / 2 * a1)
    a3, b3 = g + h / 2 * b2, -k1 * (f + h / 2 * a2)
    a4, b4 = g + h * b3, -k2 * (f + h * a3)
    f, g = f + h / 6 * (a1 + 2 * a2 + 2 * a3 + a4), g + h / 6 * (b1 + 2 * b2 + 2 * b3 + b4)
SS = [-0.6, -0.4, -0.2, 0.2, 0.4, 0.6]
FAMILY = [member(s) for s in SS]
ALT = ("A saddle surface with seven curves that run from left to right. They start on a short curve that crosses them. "
       "Arrows along the middle curve point to the next curves. They are shortest in the middle of the surface.")


@figure("g8-jac-variation", size=(FULL, 2.6), view=(-68, 38), alt=ALT)
def picture(ax):
    s = Scene(ax)
    P = np.array([[lift(x, y) for y in np.linspace(-1.3, 1.3, 27)] for x in np.linspace(-1.7, 1.7, 35)])
    s.surface(P, color="light", width=0.05, k=(0.35, 0.95))
    for q in FAMILY:
        s.curve(q[::8], color="accent", width=0.8, bias=0.3)
    s.curve(G[::8], color="ink", width=1.8, bias=0.35)
    s.curve([member(u, 1)[0] for u in np.linspace(-0.68, 0.68, 15)], color="muted", width=1.6, bias=0.3)
    for i in range(0, N + 1, 40):
        s.arrow(G[i], G[i] + 0.4 * J[i], bias=0.5, color="ink", width=0.9)
    s.draw()
    ax.point(A, r=1.7)
    ax.label(G[-1], r"\gamma", pos="right", gap=4)
    ax.label(member(-0.68, 1)[0], r"\sigma", pos="below", gap=4)
    ax.label(G[160] + 0.4 * J[160], "J", pos="above right", gap=2)
