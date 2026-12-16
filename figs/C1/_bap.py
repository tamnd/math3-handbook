"""C1, Chapter 4, helpers of the figure programs on best approximation: Chebyshev sums, Chebyshev coefficients and
the Remez algorithm, as in the Go package examples/C1/approx."""

import numpy as np


def clenshaw(c, x):
    """The Chebyshev sum c_0 T_0 + ... + c_n T_n at the points x (an array)."""
    x = np.asarray(x, float)
    b1 = np.zeros_like(x)
    b2 = np.zeros_like(x)
    for ck in c[:0:-1]:
        b1, b2 = ck + 2 * x * b1 - b2, b1
    return c[0] + x * b1 - b2


def cheb_coeffs(f, n):
    """The coefficients of the interpolant of f at the n + 1 Chebyshev points cos(j pi/n), by one FFT."""
    x = np.cos(np.arange(n + 1) * np.pi / n)
    v = f(x)
    c = np.real(np.fft.fft(np.concatenate([v, v[-2:0:-1]])))[: n + 1] / n
    c[0] /= 2
    c[n] /= 2
    return c


def _argmax_abs(e, lo, hi, k=400):
    t = np.linspace(lo, hi, k + 1)
    i = int(np.argmax(np.abs(e(t))))
    u, w = t[max(i - 1, 0)], t[min(i + 1, k)]
    g = (np.sqrt(5) - 1) / 2
    for _ in range(80):
        x1, x2 = w - g * (w - u), u + g * (w - u)
        if abs(e(np.array([x1]))[0]) > abs(e(np.array([x2]))[0]):
            w = x2
        else:
            u = x1
    x = (u + w) / 2
    return x if abs(e(np.array([x]))[0]) > abs(e(t[i:i + 1])[0]) else t[i]


def _bisect(e, lo, hi):
    elo = e(np.array([lo]))[0]
    for _ in range(100):
        mid = (lo + hi) / 2
        em = e(np.array([mid]))[0]
        if (em < 0) == (elo < 0):
            lo, elo = mid, em
        else:
            hi = mid
    return (lo + hi) / 2


def remez(f, n, a=-1.0, b=1.0, steps=40, rel=1e-13, ref=None, history=None):
    """The Remez algorithm as in the Go package: returns (c, E, max error, reference). The polynomial is
    clenshaw(c, s(x)) with s(x) = (2x - a - b)/(b - a). If history is a list, each step appends (c, E, reference)."""
    s = lambda x: (2 * np.asarray(x, float) - a - b) / (b - a)
    m = n + 2
    if ref is None:
        ref = (a + b) / 2 - (b - a) / 2 * np.cos(np.arange(m) * np.pi / (n + 1))
    ref = np.array(ref, float)
    for _ in range(steps):
        A = np.zeros((m, m))
        for k in range(n + 1):
            A[:, k] = np.cos(k * np.arccos(np.clip(s(ref), -1, 1)))
        A[:, n + 1] = (-1.0) ** np.arange(m)
        sol = np.linalg.solve(A, f(ref))
        c, E = sol[: n + 1], sol[n + 1]
        if history is not None:
            history.append((c.copy(), E, ref.copy()))
        e = lambda x, c=c: f(np.asarray(x, float)) - clenshaw(c, s(x))
        z = [a] + [_bisect(e, ref[i], ref[i + 1]) for i in range(m - 1)] + [b]
        ref = np.array([_argmax_abs(e, z[i], z[i + 1]) for i in range(m)])
        mx = np.abs(e(ref)).max()
        if mx - abs(E) <= rel * mx:
            break
    return c, E, mx, ref
