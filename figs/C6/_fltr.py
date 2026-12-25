"""Helpers for the figures of C6, Chapter 4: the designs of examples/C6/filters with numpy."""

import math

import numpy as np

PI = math.pi
BANDS = ((0.0, 0.45 * PI, 1.0, 1.0), (0.55 * PI, PI, 0.0, 1.0))


def db(a):
    return 20 * math.log10(max(a, 1e-12))


def ideal(m, wc):
    """The m + 1 taps of the ideal low-pass filter around the time m/2."""
    t = np.arange(m + 1) - m / 2
    return wc / PI * np.sinc(wc * t / PI)


def amp(h, w):
    """A(w) = sum of h[n] cos((n - m/2) w) for symmetric taps."""
    return np.cos(np.outer(np.atleast_1d(w), np.arange(len(h)) - (len(h) - 1) / 2)) @ h


def kaiser_beta(a):
    if a > 50:
        return 0.1102 * (a - 8.7)
    return 0.5842 * (a - 21) ** 0.4 + 0.07886 * (a - 21) if a >= 21 else 0.0


def kaiser(m, beta, wc):
    t = 2 * np.arange(m + 1) / m - 1
    return ideal(m, wc) * np.i0(beta * np.sqrt(np.maximum(0, 1 - t * t))) / np.i0(beta)


def attenuation(h, bands=BANDS):
    """-20 log10 of the largest error on the bands."""
    return -db(max(np.max(np.abs(amp(h, np.linspace(a, b, 6001)) - d)) for a, b, d, _ in bands))


def symmetric(c):
    """The taps of c[0] + c[1] cos w + ... + c[K] cos Kw."""
    return np.concatenate([c[:0:-1] / 2, c[:1], c[1:] / 2])


def least_squares(k, bands=BANDS):
    n = np.arange(k + 1)
    q, c = np.zeros((k + 1, k + 1)), np.zeros(k + 1)

    def integral(j, a, b):
        s = np.where(j == 0, 1, j)
        return np.where(j == 0, b - a, (np.sin(j * b) - np.sin(j * a)) / s)

    for a, b, d, v in bands:
        c += v * d * integral(n, a, b)
        q += v * (integral(n[:, None] - n, a, b) + integral(n[:, None] + n, a, b)) / 2
    return symmetric(np.linalg.solve(q, c))


def exchange(k, bands=BANDS, dense=100):
    """The 2k + 1 taps with the smallest largest weighted error, its level and the k + 2 extrema."""
    total = sum(b - a for a, b, _, _ in bands)
    w, f, v = [], [], []
    for a, b, d, u in bands:
        n = math.ceil(dense * (k + 1) * (b - a) / total)
        w.append(np.linspace(a, b, n + 1))
        f.append(np.full(n + 1, d))
        v.append(np.full(n + 1, u))
    w, f, v = map(np.concatenate, (w, f, v))
    x, r = np.cos(w), k + 2
    idx = [i * (len(w) - 1) // (r - 1) for i in range(r)]
    s = (-1.0) ** np.arange(r)
    while True:
        # The levelled polynomial solves p(x_i) + s_i d / v_i = f(x_i) in the basis cos(jw).
        m = np.cos(np.outer(w[idx], np.arange(k + 1)))
        sol = np.linalg.solve(np.column_stack([m, s / v[idx]]), f[idx])
        c, d = sol[:-1], abs(sol[-1])
        e = v * (f - np.cos(np.outer(w, np.arange(k + 1))) @ c)
        if np.max(np.abs(e)) <= d * (1 + 1e-7):
            return symmetric(c), d, w[idx]
        run = []
        for i in np.flatnonzero(np.abs(e) >= d * (1 - 1e-7)).tolist():
            if run and e[run[-1]] * e[i] > 0:
                if abs(e[i]) > abs(e[run[-1]]):
                    run[-1] = i
            else:
                run.append(i)
        while len(run) > r:
            run = run[1:] if abs(e[run[0]]) < abs(e[run[-1]]) else run[:-1]
        idx = run
