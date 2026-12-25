"""Helpers for the figures of C8, Chapter 11: orbits of the kicked rotor as cells of a grid on the square
0 <= q <= 2 pi, -pi <= p <= pi, the golden orbit, and one Runge-Kutta loop.

The rotor steps follow alg:kam-rotor of the Go package examples/C8/kam.
"""

import math

import numpy as np

from mhb.figlib import style, tint

TWO_PI = 2 * math.pi


def kick(K, q, p):
    p = p + K * np.sin(q)
    return q + p, p


def orbits(K, q, p, n):
    """n steps from the arrays q, p. Returns two arrays of shape (n + 1, len(q)); q is modulo 2 pi, p is not reduced."""
    q, p = np.array(q, float), np.array(p, float)
    Q, P = [q], [p]
    for _ in range(n):
        q, p = kick(K, q, p)
        q = np.mod(q, TWO_PI)
        Q.append(q)
        P.append(p)
    return np.array(Q), np.array(P)


def wrap(p):
    """p modulo 2 pi in [-pi, pi)."""
    return np.mod(np.asarray(p) + math.pi, TWO_PI) - math.pi


def growth(K, q, p, n):
    """The mean of the logarithm of the growth of a tangent vector per kick: near 0 on invariant curves."""
    q, p = np.array(q, float), np.array(p, float)
    u, w, s = np.ones_like(q), np.zeros_like(q), np.zeros_like(q)
    for _ in range(n):
        c = K * np.cos(q)
        u, w = (1 + c) * u + w, c * u + w
        r = np.hypot(u, w)
        s += np.log(r)
        u, w = u / r, w / r
        q, p = kick(K, q, p)
    return s / n


def cells(q, p, N):
    i = np.minimum((np.mod(q, TWO_PI) / TWO_PI * N).astype(int), N - 1)
    j = np.minimum(((wrap(p) + math.pi) / TWO_PI * N).astype(int), N - 1)
    return set(zip(i.ravel().tolist(), j.ravel().tolist()))


def draw_cells(c, marked, N, color="ink", k=0.25):
    """Fill the marked cells, joined into runs along each row."""
    h = TWO_PI / N
    rows = {}
    for i, j in marked:
        rows.setdefault(j, []).append(i)
    for j, a in rows.items():
        a.sort()
        start = prev = a[0]
        for i in a[1:] + [None]:
            if i is not None and i == prev + 1:
                prev = i
                continue
            x0, x1, y0 = start * h, (prev + 1) * h, j * h - math.pi
            c.path([(x0, y0), (x1, y0), (x1, y0 + h), (x0, y0 + h)], color=None, closed=True, fill=tint(color, k))
            if i is not None:
                start = prev = i


def golden(K, a=377, b=610):
    """The periodic orbit of the rotation number a/b through q = pi, by Newton's method, sorted by q, with p in
    (-pi, 0). It lies close to the circle with the golden frequency."""
    s = TWO_PI * a
    q = math.pi + s * np.arange(b) / b
    for _ in range(60):
        nxt, prv = np.append(q[1:], q[0] + s), np.insert(q[:-1], 0, q[-1] - s)
        e = nxt - 2 * q + prv - K * np.sin(q)
        if np.max(np.abs(e)) < 1e-11:
            break
        A = np.diag(-2 - K * np.cos(q))
        i = np.arange(b)
        A[i, (i + 1) % b] += 1
        A[i, (i - 1) % b] += 1
        q = q - np.linalg.solve(A, e)
    else:
        raise ValueError("Newton's method did not converge")
    p = wrap(q - np.insert(q[:-1], 0, q[-1] - s))
    q = np.mod(q, TWO_PI)
    k = np.argsort(q)
    q, p = q[k], p[k]
    assert np.max(np.abs(np.diff(p))) < 0.3
    q = np.concatenate([[q[-1] - TWO_PI], q, [q[0] + TWO_PI]])
    p = np.concatenate([[p[-1]], p, [p[0]]])
    a0, b0 = np.interp(0, q, p), np.interp(TWO_PI, q, p)
    m = (q > 0) & (q < TWO_PI)
    return [(0.0, a0)] + list(zip(q[m], p[m])) + [(TWO_PI, b0)]


def frame(c):
    c.path([(0, -math.pi), (TWO_PI, -math.pi), (TWO_PI, math.pi), (0, math.pi)], color="muted", closed=True,
           width=style.AXIS)
    for t, s in ((0, "0"), (math.pi, r"\pi"), (TWO_PI, r"2\pi")):
        c.label((t, -math.pi), s, pos="below", size="footnotesize")
    for t, s in ((-math.pi, r"-\pi"), (0, "0"), (math.pi, r"\pi")):
        c.label((0, t), s, pos="left", size="footnotesize")
    c.label((0.75 * TWO_PI, -math.pi - 0.05), "q", pos="below")
    c.label((-0.1, math.pi / 2), "p", pos="left")


def runge(f, y, t, h, n):
    """n steps of the classical Runge-Kutta method; returns the array of states."""
    y = np.array(y, float)
    out = [y]
    for _ in range(n):
        a = np.array(f(t, y))
        b = np.array(f(t + h / 2, y + h / 2 * a))
        d = np.array(f(t + h / 2, y + h / 2 * b))
        e = np.array(f(t + h, y + h * d))
        y = y + h / 6 * (a + 2 * b + 2 * d + e)
        t += h
        out.append(y)
    return np.array(out)
