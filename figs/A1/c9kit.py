"""Shared drawing for the figures of A1, Chapter 9 (no figure here): the exponential of a matrix, the solutions of
x' = A x as samples, phase portraits in a square window, and the arrows of a directed graph between discs.

The solutions come from the eigenvalues and eigenvectors of A (complex ones allowed), and the program checks them
against the series of e^{tA} with scaling and squaring, so the drawing cannot disagree with the matrices in the text.
"""

import math

import numpy as np

from mhb.figlib import style


def expm(A, t: float = 1.0):
    """e^{tA} by scaling and squaring: halve tA until its column sum norm is below 1/2, take 20 terms of the series,
    and square back."""
    M = np.asarray(A, float) * t
    norm = float(np.abs(M).sum(axis=0).max())
    s = max(0, math.ceil(math.log2(norm)) + 1) if norm > 0 else 0
    M = M / 2 ** s
    E, T = np.eye(len(M)), np.eye(len(M))
    for k in range(1, 21):
        T = T @ M / k
        E = E + T
    for _ in range(s):
        E = E @ E
    return E


def flow(A, x0, ts):
    """The samples x(t) = e^{tA} x0 for t in ts, from a basis of (possibly complex) eigenvectors of A."""
    A = np.asarray(A, float)
    w, V = np.linalg.eig(A)
    c = np.linalg.solve(V, np.asarray(x0, complex))
    pts = np.array([(V @ (c * np.exp(w * t))).real for t in ts])
    for t in (ts[0], ts[len(ts) // 2], ts[-1]):
        assert np.allclose(expm(A, t) @ x0, (V @ (c * np.exp(w * t))).real, rtol=1e-8, atol=1e-8)
    return pts


def frame(c, R: float):
    """The window [-R, R]^2 with the two axes in light grey."""
    c.view(-R, R, -R, R)
    c.segment((-R, 0), (R, 0), color="light", width=style.GRID)
    c.segment((0, -R), (0, R), color="light", width=style.GRID)


def eigenlines(c, A, color="accent"):
    """The lines of the real eigenvectors of A (call frame first). Returns the pairs (eigenvalue, unit vector)."""
    w, V = np.linalg.eig(np.asarray(A, float))
    out = []
    if np.all(np.abs(w.imag) < 1e-12):
        for lam, v in zip(w.real, V.real.T, strict=True):
            v = v / np.linalg.norm(v)
            c.line((0, 0), tuple(v), color=color, width=style.VECTOR)
            out.append((float(lam), v))
    return out


def orbit(c, A, x0, t0: float, t1: float, R: float, n: int = 400, at: float = 0.5, color="ink"):
    """The solution through x0 for t0 <= t <= t1, cut to the part inside 3R, with an arrowhead at the fraction `at`
    of its visible part (inside 0.9 R)."""
    pts = flow(A, x0, np.linspace(t0, t1, n))
    big = np.abs(pts).max(axis=1) < 3 * R
    pieces, cur = [], []
    for p, ok in zip(pts, big, strict=True):
        if ok:
            cur.append(tuple(p))
        elif cur:
            pieces.append(cur)
            cur = []
    if cur:
        pieces.append(cur)
    for piece in pieces:
        c.path(piece, color=color, width=style.CTRL)
    seen = [i for i, p in enumerate(pts) if np.abs(p).max() < 0.9 * R and big[i]]
    if len(seen) > 3:
        i = seen[int(at * (len(seen) - 1))]
        j = i + 1
        while j < len(pts) - 1 and np.linalg.norm(pts[j] - pts[i]) < 0.05 * R:
            j += 1
        c.arrow(tuple(pts[i]), tuple(pts[j]), color=color, width=style.CTRL)
    return pts


def bend(p, q, rp: float, rq: float, k: float = 0.0, n: int = 24):
    """Samples of the arc from the disc (p, rp) to the disc (q, rq): a quadratic curve whose middle is pushed to the
    left of p -> q by k times the distance, cut at the two circles."""
    p, q = np.asarray(p, float), np.asarray(q, float)
    d = q - p
    m = (p + q) / 2 + k * np.array([-d[1], d[0]])
    ts = np.linspace(0, 1, 400)
    pts = [(1 - t) ** 2 * p + 2 * (1 - t) * t * m + t * t * q for t in ts]
    keep = [x for x in pts if np.linalg.norm(x - p) >= rp and np.linalg.norm(x - q) >= rq]
    step = max(1, len(keep) // n)
    out = keep[::step]
    if not np.allclose(out[-1], keep[-1]):
        out.append(keep[-1])
    return [tuple(x) for x in out], tuple(m * 0.5 + ((p + q) / 2) * 0.5)
