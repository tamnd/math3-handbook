"""C1, helpers of the figure programs of Chapter 9. They follow the Go functions of examples/C1/eigen: the power
method, inverse iteration and the Rayleigh quotient iteration, the QR step on a Hessenberg matrix with the Wilkinson
shift and deflation, the Sturm count of a symmetric tridiagonal matrix, the cyclic Jacobi eigenvalue method, and the
Jacobi matrix of the Legendre polynomials. Matrices are numpy arrays."""

import math

import numpy as np


def unit(x):
    x = np.asarray(x, dtype=float)
    return x / np.linalg.norm(x)


def power(A, x0, steps):
    """The power method; returns the unit vectors x_0, ..., x_steps and the Rayleigh quotients of x_0, ..., x_{k-1}."""
    xs, rq = [unit(x0)], []
    for _ in range(steps):
        y = A @ xs[-1]
        rq.append(float(xs[-1] @ y))
        xs.append(y / np.linalg.norm(y))
    return xs, rq


def inverse(A, sigma, x0, steps):
    """Inverse iteration with the fixed shift sigma; returns the unit vectors x_0, ..., x_steps."""
    n = len(A)
    B = A - sigma * np.eye(n)
    xs = [unit(x0)]
    for _ in range(steps):
        xs.append(unit(np.linalg.solve(B, xs[-1])))
    return xs


def rqi(A, x0, steps):
    """The Rayleigh quotient iteration; returns the unit vectors x_0, x_1, ... It stops early when the residual
    ||Ax - R(x)x|| falls below 1e-14 ||A||, or when A - R(x)I is singular in floating point."""
    n = len(A)
    xs = [unit(x0)]
    for _ in range(steps):
        s = float(xs[-1] @ A @ xs[-1])
        if np.linalg.norm(A @ xs[-1] - s * xs[-1]) <= 1e-14 * np.linalg.norm(A, 2):
            break
        try:
            xs.append(unit(np.linalg.solve(A - s * np.eye(n), xs[-1])))
        except np.linalg.LinAlgError:
            break
    return xs


def rayleigh(A, x):
    return float(x @ A @ x / (x @ x))


def angle(x, v):
    """The angle between the lines of x and v."""
    c = abs(float(x @ v)) / (np.linalg.norm(x) * np.linalg.norm(v))
    return math.acos(min(1.0, c))


def wilkinson(a, b, c, d):
    """The eigenvalue of [[a, b], [c, d]] closer to d; a tie goes to the root with the plus sign."""
    m = (a + d) / 2
    r = np.sqrt(complex((a - d) * (a - d) / 4 + b * c))
    return m - r if abs(m - r - d) < abs(m + r - d) else m + r


def qr_step(h, n, s):
    """Replace the leading n x n block of the complex Hessenberg matrix h by RQ + sI, with h - sI = QR computed by
    n - 1 plane rotations, as in the Go function qrStep."""
    cs, sn = [1 + 0j] * n, [0j] * n
    for i in range(n):
        h[i, i] -= s
    for k in range(n - 1):
        x, y = h[k, k], h[k + 1, k]
        r = math.hypot(abs(x), abs(y))
        cs[k], sn[k] = (x / r, y / r) if r > 0 else (1 + 0j, 0j)
        a, b = h[k, k:n].copy(), h[k + 1, k:n].copy()
        h[k, k:n] = np.conj(cs[k]) * a + np.conj(sn[k]) * b
        h[k + 1, k:n] = -sn[k] * a + cs[k] * b
    for k in range(n - 1):
        top = min(k + 2, n)
        a, b = h[:top, k].copy(), h[:top, k + 1].copy()
        h[:top, k] = a * cs[k] + b * sn[k]
        h[:top, k + 1] = -a * np.conj(sn[k]) + b * np.conj(cs[k])
    for i in range(n):
        h[i, i] += s


def qr_history(H, steps, shift):
    """Run QR steps on the Hessenberg matrix H, with the Wilkinson shift and deflation if shift is true, and with
    s = 0 and no deflation otherwise. Returns the list of the arrays |h_{j+1,j}|, j = 1, ..., n - 1, before each step
    and after the last, and the eigenvalues found by deflation."""
    h = np.array(H, dtype=complex)
    n = len(h)
    hist, eig = [np.abs(np.diag(h, -1)).copy()], []
    for _ in range(steps):
        if shift:
            while n > 1 and abs(h[n - 1, n - 2]) <= 2.0 ** -52 * (abs(h[n - 1, n - 1]) + abs(h[n - 2, n - 2])):
                eig.append(h[n - 1, n - 1])
                n -= 1
            if n == 1:
                break
            s = wilkinson(h[n - 2, n - 2], h[n - 2, n - 1], h[n - 1, n - 2], h[n - 1, n - 1])
        else:
            s = 0
        qr_step(h, n, s)
        hist.append(np.abs(np.diag(h, -1)).copy())
    return hist, eig


def sturm_count(a, b, x):
    """The number of eigenvalues less than x of the symmetric tridiagonal matrix with diagonal a and off-diagonal
    b: the number of negative pivots of T - xI."""
    count, d = 0, 1.0
    for i in range(len(a)):
        e = b[i - 1] ** 2 / d if i > 0 else 0.0
        d = a[i] - x - e
        if d == 0:
            d = -1e-300
        if d < 0:
            count += 1
    return count


def off(A):
    """The Frobenius norm of the off-diagonal part of A."""
    return float(np.linalg.norm(A - np.diag(np.diag(A))))


def jacobi_sweeps(A, sweeps, tol=0.0):
    """Cyclic Jacobi sweeps, at most sweeps of them, stopping as the Go function JacobiEig does once
    off(A) <= tol ||A||_F; returns the final matrix and off(A) after each rotation, starting with off(A)."""
    a = np.array(A, dtype=float)
    n = len(a)
    offs = [off(a)]
    fro = float(np.linalg.norm(a))
    for _ in range(sweeps):
        if offs[-1] <= tol * fro:
            break
        for p in range(n - 1):
            for q in range(p + 1, n):
                if a[p, q] == 0:
                    offs.append(offs[-1])
                    continue
                theta = (a[q, q] - a[p, p]) / (2 * a[p, q])
                t = 1 / (abs(theta) + math.hypot(theta, 1))
                if theta < 0:
                    t = -t
                c = 1 / math.sqrt(t * t + 1)
                s = t * c
                J = np.eye(n)
                J[p, p] = J[q, q] = c
                J[p, q], J[q, p] = s, -s
                a = J.T @ a @ J
                a[p, q] = a[q, p] = 0
                offs.append(off(a))
    return a, offs


def legendre_jacobi(n):
    """The Jacobi matrix of the Legendre polynomials of order n: zero diagonal, off-diagonal k / sqrt(4k^2 - 1)."""
    J = np.zeros((n, n))
    for k in range(1, n):
        J[k - 1, k] = J[k, k - 1] = k / math.sqrt(4 * k * k - 1)
    return J
