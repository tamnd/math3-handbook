"""Helpers for the figures of G8, Chapter 6 (hori): loops on the torus R^2/Z^2 with the metric of the graph of h.

A geodesic of the graph of h solves x'' = -(Hess h(x', x')/(1 + |grad h|^2)) grad h, in the coordinates (x, y). This
form uses no Christoffel symbols, so it is a check of the package examples/G8/completeness.
"""

import math

import numpy as np


class Bump:
    """The graph of H sin^2(pi x) sin^2(pi y)."""

    def __init__(self, H=0.5):
        self.H = H

    def h(self, x, y):
        return self.H * np.sin(math.pi * x) ** 2 * np.sin(math.pi * y) ** 2

    def grad(self, p):
        k, (x, y) = math.pi, p
        return self.H * k * np.array([math.sin(2 * k * x) * math.sin(k * y) ** 2,
                                      math.sin(k * x) ** 2 * math.sin(2 * k * y)])

    def acceleration(self, p, v):
        k, (x, y) = math.pi, p
        xx = 2 * math.cos(2 * k * x) * math.sin(k * y) ** 2
        xy = math.sin(2 * k * x) * math.sin(2 * k * y)
        yy = 2 * math.sin(k * x) ** 2 * math.cos(2 * k * y)
        q = self.H * k * k * (xx * v[0] ** 2 + 2 * xy * v[0] * v[1] + yy * v[1] ** 2)
        d = self.grad(p)
        return -q / (1 + d @ d) * d

    def speed(self, p, v):
        return math.sqrt(v @ v + (self.grad(p) @ v) ** 2)

    def flow(self, p, v, t=1.0, n=8):
        """The points of the geodesic from p with the velocity v at n + 1 equal times in [0, t]."""
        h, p, v, out = t / n, np.array(p, float), np.array(v, float), [np.array(p, float)]
        for _ in range(n):
            a1 = self.acceleration(p, v)
            v2 = v + h / 2 * a1
            a2 = self.acceleration(p + h / 2 * v, v2)
            v3 = v + h / 2 * a2
            a3 = self.acceleration(p + h / 2 * v2, v3)
            v4 = v + h * a3
            a4 = self.acceleration(p + h * v3, v4)
            p = p + h / 6 * (v + 2 * v2 + 2 * v3 + v4)
            v = v + h / 6 * (a1 + 2 * a2 + 2 * a3 + a4)
            out.append(p)
        return np.array(out)

    def shoot(self, p, q, n=8, tol=1e-10):
        """The velocity v at p with exp_p(v) = q, by Newton steps from q - p."""
        v = q - p
        for _ in range(30):
            miss = q - self.flow(p, v, n=n)[-1]
            if abs(miss).sum() < tol:
                return v
            e = 1e-6
            D = np.column_stack([(self.flow(p, v + e * w, n=n)[-1] - self.flow(p, v - e * w, n=n)[-1]) / (2 * e)
                                 for w in np.eye(2)])
            v = v + np.linalg.solve(D, miss)
        raise RuntimeError("no geodesic between two neighbours")


def ends(T, loop, i):
    """The neighbours of the point i of a loop with the translation T."""
    n = len(loop)
    return (loop[i - 1] if i else loop[-1] - T), (loop[i + 1] if i < n - 1 else loop[0] + T)


def sweep(S, T, loop, n=8):
    """One sweep of alg:hori-shorten on the graph S."""
    loop = [np.array(p, float) for p in loop]
    for i in range(len(loop)):
        p, q = ends(T, loop, i)
        loop[i] = S.flow(p, S.shoot(p, q, n=n), 0.5, n)[-1]
    return loop


def length(S, T, loop, n=8):
    return sum(S.speed(p, S.shoot(p, ends(T, loop, i)[1], n=n)) for i, p in enumerate(loop))


def trace(S, T, loop, n=6):
    """The points of the broken geodesic through the loop, from loop[0] to loop[0] + T."""
    out = [loop[0]]
    for i, p in enumerate(loop):
        out.extend(S.flow(p, S.shoot(p, ends(T, loop, i)[1], n=n), 1.0, n)[1:])
    return np.array(out)
