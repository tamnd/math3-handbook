"""C1, helpers of the figure programs of Chapter 11. They follow the Go functions of examples/C1/multistep: the
Adams-Bashforth, Adams-Moulton and backward differentiation formulas built from interpolating polynomials with
exact fractions, the constants C_q and the order, the roots of rho, a run of any linear multistep method, and the
Adams pairs in PECE mode. A method is a pair (alpha, beta) of lists of Fractions with alpha[k] = 1."""

import math
from fractions import Fraction as Fr

import numpy as np

from _osm import rk4, solve


def lagrange(nodes, j):
    """Coefficients, constant term first, of the Lagrange basis polynomial of node j."""
    p = [Fr(1)]
    for m in nodes:
        if m == j:
            continue
        q = [Fr(0)] * (len(p) + 1)
        for i, c in enumerate(p):
            q[i + 1] += c / (j - m)
            q[i] -= c * m / (j - m)
        p = q
    return p


def integral(p, a, b):
    return sum(c * (Fr(b) ** (i + 1) - Fr(a) ** (i + 1)) / (i + 1) for i, c in enumerate(p))


def derivative(p, x):
    return sum(i * c * Fr(x) ** (i - 1) for i, c in enumerate(p) if i > 0)


def adams(k, nodes):
    alpha = [Fr(0)] * (k + 1)
    alpha[k], alpha[k - 1] = Fr(1), Fr(-1)
    beta = [Fr(0)] * (k + 1)
    for j in nodes:
        beta[j] = integral(lagrange(nodes, j), k - 1, k)
    return alpha, beta


def ab(p):
    return adams(p, list(range(p)))


def am(p):
    k = max(p - 1, 1)
    return adams(k, [k - p + 1 + j for j in range(p)])


def bdf(k):
    nodes = list(range(k + 1))
    alpha = [derivative(lagrange(nodes, j), k) for j in nodes]
    beta = [Fr(0)] * k + [Fr(1)]
    ak = alpha[k]
    return [a / ak for a in alpha], [b / ak for b in beta]


def method(alpha, beta):
    ak = Fr(alpha[-1])
    return [Fr(a) / ak for a in alpha], [Fr(b) / ak for b in beta]


UNSTABLE = method([-5, 4, 1], [2, 4, 0])
MILNE = method([-1, 0, 1], [Fr(1, 3), Fr(4, 3), Fr(1, 3)])


def constants(m, qmax):
    alpha, beta = m
    C = [sum(alpha)]
    for q in range(1, qmax + 1):
        C.append(sum(Fr(j) ** q / math.factorial(q) * alpha[j] - Fr(j) ** (q - 1) / math.factorial(q - 1) * beta[j]
                     for j in range(len(alpha))))
    return C


def order(m):
    """The order p and C_{p+1}."""
    C = constants(m, 30)
    for q, c in enumerate(C):
        if c != 0:
            return q - 1, c
    return 30, None


def error_constant(m):
    p, c = order(m)
    return c / sum(m[1])


def roots(m):
    return np.roots([float(a) for a in reversed(m[0])])


def run(m, f, t0, start, h, n, jac=None):
    """Continue the starting values with the method m up to y_n; implicit methods by Newton's method with jac, or
    by fixed point iteration when jac is None."""
    alpha, beta = [float(a) for a in m[0]], [float(b) for b in m[1]]
    k = len(alpha) - 1
    ys = [np.array(y, dtype=float) for y in start]
    fs = [f(t0 + i * h, y) for i, y in enumerate(ys)]
    while len(ys) <= n:
        s = len(ys) - k
        t = t0 + (s + k) * h
        g = sum(h * beta[j] * fs[s + j] - alpha[j] * ys[s + j] for j in range(k))
        y = g
        if beta[k] != 0:
            z = ys[-1].copy()
            for _ in range(50):
                d = g + h * beta[k] * f(t, z) - z
                if jac is not None:
                    d = np.linalg.solve(np.eye(len(z)) - h * beta[k] * jac(t, z), d)
                z = z + d
                if np.max(np.abs(d)) <= 1e-14 * (1 + np.max(np.abs(z))):
                    break
            y = z
        ys.append(y)
        fs.append(f(t, y))
    return np.array(ys)


def start(f, t0, y0, h, k):
    return solve(rk4, f, t0, y0, h, k - 1)


def pece(p, f, t0, start, h, n):
    """The Adams pair of order p in PECE mode; returns the values and Milne's estimates."""
    bp = [float(b) for b in ab(p)[1]]
    bc = [float(b) for b in am(p)[1]]
    cs, cc = error_constant(ab(p)), error_constant(am(p))
    w = abs(float(cc / (cs - cc)))
    kc = len(bc) - 1
    ys = [np.array(y, dtype=float) for y in start]
    fs = [f(t0 + i * h, y) for i, y in enumerate(ys)]
    est = []
    while len(ys) <= n:
        m = len(ys)
        t = t0 + m * h
        yp = ys[m - 1] + h * sum(bp[j] * fs[m - p + j] for j in range(p))
        fp = f(t, yp)
        yc = ys[m - 1] + h * (sum(bc[j] * fs[m - kc + j] for j in range(kc)) + bc[kc] * fp)
        ys.append(yc)
        fs.append(f(t, yc))
        est.append(w * float(np.max(np.abs(yc - yp))))
    return np.array(ys), est


def kepler(t, y):
    r3 = (y[0] ** 2 + y[1] ** 2) ** 1.5
    return np.array([y[2], y[3], -y[0] / r3, -y[1] / r3])


def kepler_y0(e):
    return np.array([1 - e, 0.0, 0.0, math.sqrt((1 + e) / (1 - e))])


def fine_start(f, t0, y0, h, k, sub=8):
    """Starting values by the classical Runge-Kutta method with sub steps of size h / sub between the points."""
    ys = [np.array(y0, dtype=float)]
    for i in range(k - 1):
        y = ys[-1]
        for s in range(sub):
            y = rk4(f, t0 + i * h + s * h / sub, y, h / sub)
        ys.append(y)
    return ys


def kepler_exact(t, e):
    """The solution of the Kepler problem from kepler_y0(e) at time t, by Newton's method on Kepler's equation
    E - e sin E = t."""
    E = t
    for _ in range(50):
        E -= (E - e * math.sin(E) - t) / (1 - e * math.cos(E))
    c, s, w = math.cos(E), math.sin(E), math.sqrt(1 - e * e)
    d = 1 - e * c
    return np.array([c - e, w * s, -s / d, w * c / d])


def kepler_error(ts, ys, e):
    """The largest max-norm error over the points."""
    return max(float(np.max(np.abs(y - kepler_exact(t, e)))) for t, y in zip(ts, ys))
