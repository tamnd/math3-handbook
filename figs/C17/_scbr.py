"""C17, Chapter 11: helpers for the figures of the logarithmic barrier of a polygon.

A polygon is a list of rows <a_i, x> < b_i. phi(x) = -sum log(b_i - <a_i, x>) has the gradient sum a_i / s_i and the
Hessian sum a_i a_i^T / s_i^2, with the slacks s_i. newton() runs the method of Section 11.3: the damped step
x + n / (1 + lambda) while lambda > 1/4, and the full step x + n after. ellipse() samples the boundary of the Dikin
ellipse W(x, r) = {y : <phi''(x)(y - x), y - x> < r^2}.
"""

import numpy as np


class Polygon:
    def __init__(self, rows, rhs):
        self.A = np.asarray(rows, float)
        self.b = np.asarray(rhs, float)

    def slack(self, x):
        return self.b - self.A @ np.asarray(x, float)

    def inside(self, x):
        return bool(np.all(self.slack(x) > 0))

    def phi(self, x):
        return float(-np.log(self.slack(x)).sum())

    def grad_hess(self, x):
        s = self.slack(x)
        g = (self.A / s[:, None]).sum(axis=0)
        h = (self.A.T / s**2) @ self.A
        return g, h

    def newton(self, x0, steps):
        x = np.asarray(x0, float)
        out = []
        for _ in range(steps):
            g, h = self.grad_hess(x)
            n = -np.linalg.solve(h, g)
            lam = float(np.sqrt(-g @ n))
            out.append((x.copy(), lam))
            x = x + (n / (1 + lam) if lam > 0.25 else n)
        return out

    def local(self, x, y):
        _, h = self.grad_hess(x)
        d = np.asarray(y, float) - np.asarray(x, float)
        return float(np.sqrt(d @ h @ d))

    def ellipse(self, x, r=1.0, n=200):
        _, h = self.grad_hess(x)
        w, v = np.linalg.eigh(h)
        t = np.linspace(0, 2 * np.pi, n, endpoint=False)
        u = np.stack([np.cos(t), np.sin(t)])
        return (np.asarray(x, float)[:, None] + r * v @ (u / np.sqrt(w)[:, None])).T


# The polygon of the volume: x1 + x2 <= 4, x1 + 3 x2 <= 6, x1 <= 3, x1 >= 0, x2 >= 0. Its vertices.
VOLUME = Polygon([(1, 1), (1, 3), (1, 0), (-1, 0), (0, -1)], [4, 6, 3, 0, 0])
VOLUME_VERTICES = [(0, 0), (3, 0), (3, 1), (0, 2)]
