"""C3, helpers of the figure programs of Chapter 5. They follow the Go functions of examples/C3/svd: the blurring
matrix, the signal and the noisy right side of the deblurring problem, the linear congruential generator, Givens
rotations and the Householder vector of examples/C3/qr, the Golub-Kahan bidiagonalization, and the Golub-Reinsch
algorithm with its trace of the last superdiagonal entry. They also draw the grey picture of Section 5.5."""

import math

import numpy as np

from mhb.figlib.tikz import tint

EPS = 2.0 ** -52


def lcg(n, seed=1):
    """The numbers s/2^31 - 0.5 of examples/C3/svd.LCG: s <- (1103515245 s + 12345) mod 2^31."""
    out, s = [], seed
    for _ in range(n):
        s = (1103515245 * s + 12345) % 2**31
        out.append(s / 2**31 - 0.5)
    return np.array(out)


def blur(n=64, s=3.0):
    """The blurring matrix exp(-(i - j)^2 / (2 s^2)) / (s sqrt(2 pi)) of order n."""
    i = np.arange(n)
    return np.exp(-(i[:, None] - i[None, :]) ** 2 / (2 * s * s)) / (s * math.sqrt(2 * math.pi))


def signal(n=64):
    """A box on (0.2, 0.45) and a bump of height 0.8 at 0.7, at the points t = (i + 1/2) / n."""
    t = (np.arange(n) + 0.5) / n
    return np.where((t > 0.2) & (t < 0.45), 1.0, 0.0) + 0.8 * np.exp(-((t - 0.7) / 0.08) ** 2)


def problem():
    """The deblurring problem of Section 5.6: A = blur(64, 3), the signal x and b = A x + e, where e is lcg(64, 7)
    scaled to the norm 10^-3 ||A x||."""
    A, x = blur(), signal()
    bex = A @ x
    e = lcg(64, 7)
    e *= 1e-3 * np.linalg.norm(bex) / np.linalg.norm(e)
    return A, x, bex, bex + e


def hypot(p, q):
    """math.Hypot of Go: the larger value times sqrt(1 + (smaller/larger)^2)."""
    p, q = abs(p), abs(q)
    if p < q:
        p, q = q, p
    if p == 0:
        return 0.0
    q /= p
    return p * math.sqrt(1 + q * q)


def givens(a, b):
    """qr.Givens: c, s, r with [c s; -s c] (a, b) = (r, 0)."""
    if b == 0:
        return 1.0, 0.0, a
    if abs(b) > abs(a):
        t = a / b
        u = math.copysign(math.sqrt(1 + t * t), b)
        s = 1 / u
        return t / u, s, b * u
    t = b / a
    u = math.copysign(math.sqrt(1 + t * t), a)
    c = 1 / u
    return c, t / u, a * u


def house(x):
    """qr.House: v with v[0] = 1, beta and alpha with (I - beta v v^T) x = alpha e_1."""
    x = np.asarray(x, float)
    m = np.max(np.abs(x))
    norm = 0.0 if m == 0 else m * math.sqrt(float(np.sum((x / m) ** 2)))
    v = x.copy()
    if norm == 0:
        v[0] = 1
        return v, 0.0, 0.0
    alpha = norm if x[0] < 0 else -norm
    v0 = x[0] - alpha
    v = v / v0
    v[0] = 1
    return v, -v0 / alpha, alpha


def bidiagonalize(A, frames=None):
    """The diagonal d and superdiagonal e of the Golub-Kahan bidiagonal form of A (m >= n). If frames is a list, the
    matrix after each reflection is appended to it."""
    W = np.array(A, float)
    m, n = W.shape
    d, e = np.zeros(n), np.zeros(max(n - 1, 0))
    for k in range(n):
        v, beta, alpha = house(W[k:, k])
        W[k:, k:] -= beta * np.outer(v, v @ W[k:, k:])
        W[k + 1:, k] = 0
        W[k, k] = d[k] = alpha if beta != 0 else W[k, k]
        if frames is not None:
            frames.append(W.copy())
        if k < n - 2:
            w, gamma, delta = house(W[k, k + 1:])
            W[k:, k + 1:] -= gamma * np.outer(W[k:, k + 1:] @ w, w)
            W[k, k + 2:] = 0
            if gamma != 0:
                W[k, k + 1] = delta
            e[k] = W[k, k + 1]
            if frames is not None:
                frames.append(W.copy())
        elif k == n - 2:
            e[k] = W[k, k + 1]
    return d, e


def shift(d, e, lo, hi):
    """The eigenvalue of the trailing 2 by 2 block of B^T B nearer its last diagonal entry, as in svd.Shift."""
    a = d[hi - 1] ** 2 + (e[hi - 2] ** 2 if hi - 1 > lo else 0.0)
    b = d[hi - 1] * e[hi - 1]
    c = d[hi] ** 2 + e[hi - 1] ** 2
    delta = (a - c) / 2
    if delta == 0:
        return c - abs(b)
    return c - b * b / (delta + math.copysign(hypot(delta, b), delta))


def step(d, e, lo, hi, mu, bulges=None):
    """One implicit QR step with the shift mu on the block lo..hi, as svd.Step. If bulges is a list, the position of
    the bulge after each rotation is appended to it."""
    y, z = d[lo] ** 2 - mu, d[lo] * e[lo]
    for k in range(lo, hi):
        c, s, r = givens(y, z)
        if k > lo:
            e[k - 1] = r
        dk, ek = c * d[k] + s * e[k], -s * d[k] + c * e[k]
        bulge = s * d[k + 1]
        d[k + 1] *= c
        if bulges is not None:
            bulges.append((k + 1, k))
        c, s, r = givens(dk, bulge)
        d[k] = r
        e[k], d[k + 1] = c * ek + s * d[k + 1], -s * ek + c * d[k + 1]
        if k + 1 < hi:
            y, z = e[k], s * e[k + 1]
            e[k + 1] *= c
        if bulges is not None:
            bulges.append((k, k + 2) if k + 1 < hi else None)


def zero_shift_step(d, e, lo, hi):
    """The zero-shift step of Demmel and Kahan, as svd.ZeroShiftStep."""
    cs, oldcs, oldsn = 1.0, 1.0, 0.0
    for i in range(lo, hi):
        cs, sn, r = givens(d[i] * cs, e[i])
        if i > lo:
            e[i - 1] = oldsn * r
        oldcs, oldsn, d[i] = givens(oldcs * r, d[i + 1] * sn)
    h = d[hi] * cs
    d[hi], e[hi - 1] = h * oldcs, h * oldsn


def golub_reinsch(d, e):
    """The singular values (absolute values of d on return) and the trace of svd.GolubReinsch: after each step, |e|
    at the end of the active block and the end index of the block. The matrix must have no zero diagonal entry."""
    d, e = list(map(float, d)), list(map(float, e))
    n = len(d)
    last, block = [], []
    while True:
        for i in range(n - 1):
            if abs(e[i]) <= EPS * (abs(d[i]) + abs(d[i + 1])):
                e[i] = 0.0
        hi = n - 1
        while hi > 0 and e[hi - 1] == 0:
            hi -= 1
        if hi == 0:
            return np.array(sorted(map(abs, d), reverse=True)), last, block
        lo = hi - 1
        while lo > 0 and e[lo - 1] != 0:
            lo -= 1
        mu = shift(d, e, lo, hi)
        if mu <= EPS * d[lo] * d[lo]:
            zero_shift_step(d, e, lo, hi)
        else:
            step(d, e, lo, hi, mu)
        last.append(abs(e[hi - 1]))
        block.append(hi)


def picture(n=48):
    """The grey picture of Section 5.5, values from 0 (white) to 1 (black): a light background that darkens to the
    right, a dark disc, a mid-grey square and a dark diagonal bar at the upper right."""
    y, x = np.mgrid[0:n, 0:n] + 0.5
    P = 0.08 + 0.12 * x / n
    P = np.where((x - 15) ** 2 + (y - 17) ** 2 <= 10.5 ** 2, 0.85, P)
    P = np.where((x >= 27) & (x <= 43) & (y >= 26) & (y <= 42), 0.5, P)
    P = np.where((np.abs((x - y) - 22) <= 2.2) & (x >= 26) & (x <= 45), 0.95, P)
    return P


def grey(c, M, x0, y0, side, levels=16):
    """Draws the matrix M (values from 0 to 1, row 0 on top) as a square of grey cells with lower left corner
    (x0, y0) and the given side, merging runs of equal grey in a row. Each cell reaches a little into the row
    below, so that no seam shows between the rows."""
    n = M.shape[0]
    h = side / n
    Q = np.clip(np.rint(np.clip(M, 0, 1) * levels), 0, levels).astype(int)
    for i in range(n):
        j = 0
        while j < n:
            k = j
            while k + 1 < n and Q[i, k + 1] == Q[i, j]:
                k += 1
            if Q[i, j] > 0:
                ya = y0 + side - (i + 1) * h - (0.3 * h if i < n - 1 else 0)
                yb = y0 + side - i * h
                c.polygon([(x0 + j * h, ya), (x0 + (k + 1) * h, ya), (x0 + (k + 1) * h, yb),
                           (x0 + j * h, yb)], fill=tint("ink", 1 - Q[i, j] / levels), color=None)
            j = k + 1
    c.polygon([(x0, y0), (x0 + side, y0), (x0 + side, y0 + side), (x0, y0 + side)], color="ink", width=0.4)
