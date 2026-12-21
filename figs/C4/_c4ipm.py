"""C4, helpers shared by the figure programs of Chapter 9: Python copies of the programs of examples/C4/interior.

The generator splitmix64 and the random linear programs, the Newton system of the primal-dual conditions solved by
the normal equations A D A^T dy = r, the short-step method, Mehrotra's predictor-corrector method from x = s = e,
y = 0, the point of the central path for a given mu, and the level curves of a convex function in the plane."""

import math

import numpy as np

MASK = (1 << 64) - 1


class Rand:
    """splitmix64, as Rand in Go."""

    def __init__(self, seed):
        self.state = seed & MASK

    def uint64(self):
        self.state = (self.state + 0x9E3779B97F4A7C15) & MASK
        z = self.state
        z = ((z ^ (z >> 30)) * 0xBF58476D1CE4E5B9) & MASK
        z = ((z ^ (z >> 27)) * 0x94D049BB133111EB) & MASK
        return z ^ (z >> 31)

    def float(self):
        return (self.uint64() >> 11) / float(1 << 53)

    def int(self, lo, hi):
        return lo + self.uint64() % (hi - lo + 1)


def random_lp(m, n, r):
    """As RandomLP in Go: integer A in [-5, 5], b = A x0 with x0 in [1, 5], c = A^T y0 + s0, y0 in [-3, 3]."""
    A = [[r.int(-5, 5) for _ in range(n)] for _ in range(m)]
    x0 = [r.int(1, 5) for _ in range(n)]
    y0 = [r.int(-3, 3) for _ in range(m)]
    b = [sum(A[i][j] * x0[j] for j in range(n)) for i in range(m)]
    c = [sum(A[i][j] * y0[i] for i in range(m)) for j in range(n)]
    c = [v + r.int(1, 5) for v in c]
    return np.array(A, float), np.array(b, float), np.array(c, float)


DIET = (np.array([[2, 1, -1, 0, 0], [1, 1, 0, -1, 0], [1, 3, 0, 0, -1]], float), np.array([4, 3, 6], float),
        np.array([3, 2, 0, 0, 0], float))


def newton(A, L, x, s, rp, rd, rc):
    """Solve A dx = rp, A^T dy + ds = rd, S dx + X ds = rc with the Cholesky factor L of A D A^T, D = X S^-1."""
    r = rp - A @ ((rc - x * rd) / s)
    dy = np.linalg.solve(L.T, np.linalg.solve(L, r))
    ds = rd - A.T @ dy
    dx = (rc - x * ds) / s
    return dx, dy, ds


def factor(A, x, s):
    return np.linalg.cholesky((A * (x / s)) @ A.T)


def max_step(x, d, cap=1.0):
    neg = d < 0
    return min(cap, float(np.min(-x[neg] / d[neg]))) if neg.any() else cap


def primal_dual(A, b, c, eps=1e-9, limit=100):
    """Mehrotra's predictor-corrector method, as PrimalDual in Go. It returns the list of (x, y, s, mu)."""
    m, n = A.shape
    x, y, s = np.ones(n), np.zeros(m), np.ones(n)
    nb, nc = 1 + np.linalg.norm(b), 1 + np.linalg.norm(c)
    out = []
    for k in range(limit + 1):
        rp, rd = b - A @ x, c - A.T @ y - s
        mu = x @ s / n
        out.append((x.copy(), y.copy(), s.copy(), mu))
        if (mu < eps and np.linalg.norm(rp) < eps * nb and np.linalg.norm(rd) < eps * nc) or k == limit:
            return out
        L = factor(A, x, s)
        ax, _, az = newton(A, L, x, s, rp, rd, -x * s)
        ap, ad = max_step(x, ax), max_step(s, az)
        sigma = (((x + ap * ax) @ (s + ad * az) / n) / mu) ** 3
        dx, dy, ds = newton(A, L, x, s, rp, rd, sigma * mu - x * s - ax * az)
        ap, ad = min(1.0, 0.99 * max_step(x, dx, math.inf)), min(1.0, 0.99 * max_step(s, ds, math.inf))
        x, y, s = x + ap * dx, y + ad * dy, s + ad * ds


def central_point(A, b, c, mu):
    """The point of the central path with x_j s_j = mu, as CentralPoint in Go."""
    m, n = A.shape
    x, y, s = np.ones(n), np.zeros(m), np.ones(n)
    for _ in range(100):
        rp, rd, rc = b - A @ x, c - A.T @ y - s, mu - x * s
        if np.linalg.norm(rp) + np.linalg.norm(rd) + np.linalg.norm(rc) < 1e-14 * (1 + mu):
            break
        dx, dy, ds = newton(A, factor(A, x, s), x, s, rp, rd, rc)
        a = min(1.0, 0.99 * min(max_step(x, dx, math.inf), max_step(s, ds, math.inf)))
        x, y, s = x + a * dx, y + a * dy, s + a * ds
    return x, y, s


def short_step(A, b, c, x, y, s, theta=0.4, eps=1e-8, limit=1000):
    """The short-step method with sigma = 1 - theta/sqrt(n), as ShortStep in Go. It returns the list of (x, s, mu)."""
    n = len(x)
    sigma = 1 - theta / math.sqrt(n)
    zp, zd = np.zeros(len(b)), np.zeros(n)
    out = []
    for k in range(limit + 1):
        mu = x @ s / n
        out.append((x.copy(), s.copy(), mu))
        if mu < eps or k == limit:
            return out
        dx, dy, ds = newton(A, factor(A, x, s), x, s, zp, zd, sigma * mu - x * s)
        x, y, s = x + dx, y + dy, s + ds


def proximity(x, s):
    mu = x @ s / len(x)
    return float(np.linalg.norm(x * s - mu) / mu)


def level_curve(f, center, value, n=120, r_max=50.0):
    """The level curve f = value of a convex function f with its minimum at center, found by bisection along n rays
    from center (f may be +inf outside its domain)."""
    cx, cy = center
    pts = []
    for k in range(n):
        a = 2 * math.pi * k / n
        d = (math.cos(a), math.sin(a))
        lo, hi = 0.0, 1e-3
        while hi < r_max and f((cx + hi * d[0], cy + hi * d[1])) < value:
            lo, hi = hi, 2 * hi
        for _ in range(60):
            mid = (lo + hi) / 2
            if f((cx + mid * d[0], cy + mid * d[1])) < value:
                lo = mid
            else:
                hi = mid
        pts.append((cx + lo * d[0], cy + lo * d[1]))
    return pts
