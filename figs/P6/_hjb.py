"""Helpers for the figures of P6, Chapter 10 (Stochastic control and the Hamilton-Jacobi-Bellman equation).

The noise comes from SplitMix64 with the Box-Muller transform, the generator of the Go package examples/P6/control.
Path k of a figure with n steps uses the normals number k n, ..., (k + 1) n - 1 of one Source with the seed of the
figure: 1001 for fig:hjb-controlled, 1002 for fig:hjb-dpp, 1003 for fig:hjb-lqr-paths, 1004 for fig:hjb-merton-wealth.
"""

import math

import numpy as np

GAMMA = 0x9E3779B97F4A7C15


def uniforms(seed, count, start=0):
    """The uniforms number start, ..., start + count - 1 of the Source of examples/P6/control with the seed: the
    k-th state of SplitMix64 is seed + k * 0x9E3779B97F4A7C15 modulo 2^64."""
    k = np.arange(start + 1, start + count + 1, dtype=np.uint64)
    z = np.uint64(seed) + k * np.uint64(GAMMA)
    z = (z ^ (z >> np.uint64(30))) * np.uint64(0xBF58476D1CE4E5B9)
    z = (z ^ (z >> np.uint64(27))) * np.uint64(0x94D049BB133111EB)
    z = z ^ (z >> np.uint64(31))
    return ((z >> np.uint64(11)).astype(np.float64) + 0.5) / float(1 << 53)


def normals(seed, count):
    """The first count normals of the Source (count even), by Box-Muller on consecutive pairs of uniforms, as
    Source.Normals returns them."""
    x = uniforms(seed, 2 * (count // 2))
    u, v = x[0::2], x[1::2]
    r = np.sqrt(-2 * np.log(u))
    out = np.empty(count)
    out[0::2], out[1::2] = r * np.cos(2 * np.pi * v), r * np.sin(2 * np.pi * v)
    return out


def increments(seed, paths, steps, t):
    """Brownian increments: row k holds the increments of path k on a grid of the given number of steps on [0, t]."""
    return math.sqrt(t / steps) * normals(seed, paths * steps).reshape(paths, steps)


def euler(x0, drift, dw, h, noise):
    """The Euler scheme x_{j+1} = x_j + drift(j h, x_j) h + noise dw_j for one row of increments."""
    x = np.empty(len(dw) + 1)
    x[0] = x0
    for j, d in enumerate(dw):
        x[j + 1] = x[j] + drift(j * h, x[j]) * h + noise * d
    return x


def riccati(a, b, q, r, g_t, horizon, n):
    """The solution p of p' = -2 a p + (b^2 / r) p^2 - q with p(horizon) = g_t, by the classical Runge-Kutta method
    backward in time with n steps, as Riccati in examples/P6/control. Returns the times and the values."""
    def rhs(p):
        return -2 * a * p + b * b / r * p * p - q
    h = horizon / n
    p = np.empty(n + 1)
    p[n] = g_t
    for k in range(n, 0, -1):
        y = p[k]
        k1 = rhs(y)
        k2 = rhs(y - h / 2 * k1)
        k3 = rhs(y - h / 2 * k2)
        k4 = rhs(y - h * k3)
        p[k - 1] = y - h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
    return np.linspace(0, horizon, n + 1), p


def log_phi(z):
    """The logarithm of the standard normal distribution function, by erfc."""
    return math.log(0.5 * math.erfc(-z / math.sqrt(2)))


def v_eps(x, eps):
    """The value of ex:hjb-vanishing at the time to go 1: -1/2 - eps log[e^{-x/eps} Phi((x-1)/sqrt eps) +
    e^{x/eps} Phi(-(x+1)/sqrt eps)], computed with logarithms."""
    s = math.sqrt(eps)
    l1 = -x / eps + log_phi((x - 1) / s)
    l2 = x / eps + log_phi(-(x + 1) / s)
    m = max(l1, l2)
    return -0.5 - eps * (m + math.log(math.exp(l1 - m) + math.exp(l2 - m)))


def hopf_lax(x):
    """min over y of (x - y)^2 / 2 + |y|: x^2 / 2 for |x| <= 1 and |x| - 1/2 beyond."""
    return x * x / 2 if abs(x) <= 1 else abs(x) - 0.5


def thin(t, y, cols=300):
    """The points (t, y) of a long path, with the least and the largest value kept in each of cols columns."""
    keep = {0, len(t) - 1}
    for part in np.array_split(np.arange(len(t)), min(cols, len(t))):
        keep.add(int(part[np.argmin(y[part])]))
        keep.add(int(part[np.argmax(y[part])]))
    return [(round(float(t[i]), 4), round(float(y[i]), 4)) for i in sorted(keep)]


def curve(f, x0, x1, n=200):
    """The points (x, f(x)) at n + 1 equally spaced x in [x0, x1]."""
    return [(round(x, 5), round(float(f(x)), 5)) for x in np.linspace(x0, x1, n + 1)]
