"""C3, helpers of the figure programs of Chapter 7. They follow the Go functions of examples/C3/hqr: Householder
vectors, the reduction to Hessenberg form, one Francis double shift step on a window, the Francis algorithm with
deflation and exceptional shifts, the implicit symmetric QR step with the Wilkinson shift, and the secular function
of a rank-one change. The helpers also run the explicit QR iteration with a given shift rule."""

import math

import numpy as np

from _arn import lcg

EPS = 2.0 ** -52


def lcg_matrix(n, seed):
    """An n by n matrix filled row by row from the generator lcg of examples/C3/krylov."""
    return lcg(n * n, seed).reshape(n, n)


def house(x):
    """v with v[0] = 1 and beta with (I - beta v v^T) x a multiple of e_1, as hqr.house."""
    x = np.asarray(x, dtype=float)
    sigma = float(x[1:] @ x[1:])
    v = x.copy()
    v[0] = 1.0
    if sigma == 0:
        return v, 0.0
    mu = math.sqrt(x[0] ** 2 + sigma)
    v0 = x[0] - mu if x[0] <= 0 else -sigma / (x[0] + mu)
    beta = 2 * v0 * v0 / (sigma + v0 * v0)
    v[1:] = x[1:] / v0
    return v, beta


def hessenberg(A, frames=None):
    """H = Q^T A Q upper Hessenberg by n - 2 reflections, as hqr.Hessenberg. frames gets a copy of H after each."""
    H = np.array(A, dtype=float)
    n = len(H)
    Q = np.eye(n)
    for k in range(n - 2):
        v, beta = house(H[k + 1:, k])
        P = np.eye(n)
        P[k + 1:, k + 1:] -= beta * np.outer(v, v)
        H = P @ H @ P
        H[k + 2:, k] = 0
        Q = Q @ P
        if frames is not None:
            frames.append(H.copy())
    return H, Q


def francis_step(T, l, hi, s, t, frames=None):
    """One Francis double shift step on rows and columns l..hi of T, in place, with the shifts the roots of
    x^2 - s x + t, as hqr.Step. frames gets a copy of T after each reflection."""
    n = len(T)
    x = T[l, l] ** 2 + T[l, l + 1] * T[l + 1, l] - s * T[l, l] + t
    y = T[l + 1, l] * (T[l, l] + T[l + 1, l + 1] - s)
    z = T[l + 1, l] * T[l + 2, l + 1]
    for k in range(l, hi - 1):
        v, beta = house([x, y, z])
        q, r = max(l, k - 1), min(k + 3, hi)
        T[k:k + 3, q:] -= beta * np.outer(v, v @ T[k:k + 3, q:])
        T[:r + 1, k:k + 3] -= beta * np.outer(T[:r + 1, k:k + 3] @ v, v)
        if k > l:
            T[k + 1, k - 1] = T[k + 2, k - 1] = 0
        if frames is not None:
            frames.append(T.copy())
        x, y = T[k + 1, k], T[k + 2, k]
        if k < hi - 2:
            z = T[k + 3, k]
    v, beta = house([x, y])
    T[hi - 1:hi + 1, hi - 2:] -= beta * np.outer(v, v @ T[hi - 1:hi + 1, hi - 2:])
    T[:hi + 1, hi - 1:hi + 1] -= beta * np.outer(T[:hi + 1, hi - 1:hi + 1] @ v, v)
    T[hi, hi - 2] = 0
    if frames is not None:
        frames.append(T.copy())


def francis(H, log=None):
    """The real Schur form of the upper Hessenberg H by the Francis algorithm, as hqr.Francis, without the Schur
    vectors and without splitting real 2 by 2 blocks. Returns T and the number of steps. log, if a list, gets for
    each step the pair (hi, |t_{hi, hi-1}|) after it, and a pair (l, 0) at each split of the window at l."""
    T = np.array(H, dtype=float)
    n = len(T)
    hi, its, total = n - 1, 0, 0
    while hi >= 0:
        l = hi
        while l > 0:
            if abs(T[l, l - 1]) <= EPS * (abs(T[l - 1, l - 1]) + abs(T[l, l])):
                T[l, l - 1] = 0
                if log is not None:
                    log.append((l, 0.0))
                break
            l -= 1
        if l >= hi - 1:
            hi, its = l - 1, 0
            continue
        its += 1
        total += 1
        if its in (10, 20):
            w = abs(T[hi, hi - 1]) + abs(T[hi - 1, hi - 2])
            h = T[hi, hi] + 0.75 * w
            s, t = 2 * h, h * h + 0.4375 * w * w
        else:
            s = T[hi - 1, hi - 1] + T[hi, hi]
            t = T[hi - 1, hi - 1] * T[hi, hi] - T[hi - 1, hi] * T[hi, hi - 1]
        francis_step(T, l, hi, s, t)
        if log is not None:
            log.append((hi, abs(T[hi, hi - 1])))
    return T, total


def wilkinson(a, b, c):
    """The eigenvalue of the 2 by 2 matrix with rows (a, b) and (b, c) closer to c, as hqr.Wilkinson."""
    if b == 0:
        return c
    delta = (a - c) / 2
    sg = 1.0 if delta >= 0 else -1.0
    return c - b * b / (delta + sg * math.hypot(delta, b))


def qr_iterate(A, shift, steps):
    """The explicit shifted QR iteration A <- R Q + mu I with A - mu I = Q R, where mu = shift(A). Returns the list
    of |a_{n, n-1}| after each step."""
    A = np.array(A, dtype=float)
    n = len(A)
    out = []
    for _ in range(steps):
        mu = shift(A)
        Q, R = np.linalg.qr(A - mu * np.eye(n))
        A = R @ Q + mu * np.eye(n)
        out.append(abs(A[n - 1, n - 2]))
    return out, A


def rayleigh(A):
    return A[-1, -1]


def wilkinson_of(A):
    return wilkinson(A[-2, -2], A[-1, -2], A[-1, -1])


def secular(d, z, rho, lam):
    """f(lam) = 1 + rho sum z_j^2 / (d_j - lam)."""
    return 1 + rho * sum(zj * zj / (dj - lam) for dj, zj in zip(d, z))


def secular_roots(d, z, rho):
    """The roots of the secular function for increasing d and rho > 0 by bisection: one in each (d_i, d_{i+1})
    and one in (d_n, d_n + rho ||z||^2)."""
    ends = list(d) + [d[-1] + rho * float(np.dot(z, z))]
    out = []
    for a, b in zip(ends[:-1], ends[1:]):
        lo, hi = a, b
        for _ in range(200):
            m = (lo + hi) / 2
            if m in (lo, hi):
                break
            if secular(d, z, rho, m) < 0:
                lo = m
            else:
                hi = m
        out.append((lo + hi) / 2)
    return np.array(out)


def balance(A):
    """D A D^-1 for a diagonal D of powers of 2 that makes the off-diagonal row and column sums close, as
    hqr.Balance (Parlett and Reinsch)."""
    B = np.array(A, dtype=float)
    n = len(B)
    done = False
    while not done:
        done = True
        for i in range(n):
            c = sum(abs(B[j, i]) for j in range(n) if j != i)
            r = sum(abs(B[i, j]) for j in range(n) if j != i)
            if c == 0 or r == 0:
                continue
            f, s = 1.0, c + r
            while c < r / 2:
                c, r, f = 2 * c, r / 2, 2 * f
            while c >= 2 * r:
                c, r, f = c / 2, 2 * r, f / 2
            if c + r < 0.95 * s:
                done = False
                B[i, :] /= f
                B[:, i] *= f
    return B


def companion(c):
    """The companion matrix of x^n + c[n-1] x^(n-1) + c[n-2] x^(n-2) + and so on down to c[0], as hqr.Companion."""
    n = len(c)
    C = np.zeros((n, n))
    C[1:, :-1] = np.eye(n - 1)
    C[:, -1] = -np.asarray(c, dtype=float)
    return C


def schur_eigs(T):
    """The eigenvalues of a real Schur form, from its 1 by 1 and 2 by 2 diagonal blocks."""
    n, out, i = len(T), [], 0
    while i < n:
        if i + 1 < n and T[i + 1, i] != 0:
            out.extend(np.linalg.eigvals(T[i:i + 2, i:i + 2]))
            i += 2
        else:
            out.append(complex(T[i, i]))
            i += 1
    return np.array(out)
