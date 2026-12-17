"""C3, helpers of the figure programs of Chapter 9. They follow the Go functions of examples/C3/classical: the
5-point matrix of the m by m grid (4 on the diagonal, -1 for each pair of neighbours, points numbered row by row),
Jacobi, Gauss-Seidel and SOR sweeps in the natural order, the Chebyshev semi-iterative method with the same
parameters omega_k, and the red-black order. There is also a heat map that draws each run of cells of a row with
the same shade as one rectangle."""

import math

import numpy as np

from mhb.figlib.tikz import tint


def five_point(m):
    """The 5-point matrix of the m by m grid as a dense array."""
    n = m * m
    A = 4.0 * np.eye(n)
    for v in range(n):
        i, j = divmod(v, m)
        for di, dj in ((-1, 0), (0, -1), (0, 1), (1, 0)):
            if 0 <= i + di < m and 0 <= j + dj < m:
                A[v, (i + di) * m + j + dj] = -1.0
    return A


def jacobi_eigs(m):
    """The eigenvalues (cos k pi h + cos l pi h)/2 of the Jacobi matrix of the model problem, h = 1/(m + 1)."""
    h = 1 / (m + 1)
    return sorted((math.cos(k * math.pi * h) + math.cos(l * math.pi * h)) / 2
                  for k in range(1, m + 1) for l in range(1, m + 1))


def optimal_omega(rho):
    return 2 / (1 + math.sqrt(1 - rho * rho))


def young_radius(mu, w):
    """rho of SOR for a consistently ordered matrix with the Jacobi radius mu: the larger root t of
    t^2 - w mu t + w - 1 = 0, squared, below the best omega, and w - 1 above it."""
    d = w * w * mu * mu - 4 * (w - 1)
    if d <= 0:
        return w - 1
    return ((w * mu + math.sqrt(d)) / 2) ** 2


def young_roots(mu, w):
    """The two roots lambda of (lambda + w - 1)^2 = lambda w^2 mu^2, as complex numbers."""
    a = w * w * mu * mu
    # lambda^2 + (2(w - 1) - a) lambda + (w - 1)^2 = 0
    p, q = 2 * (w - 1) - a, (w - 1) ** 2
    s = complex(p * p - 4 * q) ** 0.5
    return (-p + s) / 2, (-p - s) / 2


def sor_matrix(m, w):
    """The iteration matrix (D - w L)^-1 ((1 - w) D + w U) of SOR in the natural order."""
    A = five_point(m)
    D = np.diag(np.diag(A))
    L, U = -np.tril(A, -1), -np.triu(A, 1)
    return np.linalg.solve(D - w * L, (1 - w) * D + w * U)


def sweep(x, b, m, w):
    """One SOR sweep in place in the natural order, for the 5-point matrix."""
    for v in range(m * m):
        i, j = divmod(v, m)
        s = b[v]
        if i > 0:
            s += x[v - m]
        if i < m - 1:
            s += x[v + m]
        if j > 0:
            s += x[v - 1]
        if j < m - 1:
            s += x[v + 1]
        x[v] += w * (s / 4 - x[v])


def history(m, method, tol=1e-6, maxit=5000):
    """The relative residuals of a method on the m by m grid with b = ones and x0 = 0, until tol. The methods are
    "jacobi", "gs", "sor" (the best omega) and "cheb" (Chebyshev acceleration of Jacobi)."""
    A = five_point(m)
    n = m * m
    b = np.ones(n)
    nb = np.linalg.norm(b)
    rho = math.cos(math.pi / (m + 1))
    x = np.zeros(n)
    hist = [1.0]
    if method == "cheb":
        lo, hi = 4 * (1 - rho), 4 * (1 + rho)
        gamma, sigma = 2 / (lo + hi), (hi + lo) / (hi - lo)
        old = np.zeros(n)
        w = 1.0
        for k in range(1, maxit + 1):
            r = b - A @ x
            if k > 1:
                hist.append(np.linalg.norm(r) / nb)
                if hist[-1] <= tol:
                    return hist
            w = 1.0 if k == 1 else (1 / (1 - 1 / (2 * sigma**2)) if k == 2 else 1 / (1 - w / (4 * sigma**2)))
            old, x = x, w * (x + gamma * r - old) + old
        return hist
    w = {"gs": 1.0, "sor": optimal_omega(rho)}.get(method)
    for _ in range(maxit):
        if method == "jacobi":
            x = x + (b - A @ x) / 4
        else:
            sweep(x, b, m, w)
        hist.append(np.linalg.norm(b - A @ x) / nb)
        if hist[-1] <= tol:
            break
    return hist


def red_black(m):
    """The red-black order: the points with i + j even, then those with i + j odd, each in the natural order."""
    red = [v for v in range(m * m) if sum(divmod(v, m)) % 2 == 0]
    return red + [v for v in range(m * m) if sum(divmod(v, m)) % 2 == 1]


def lcg(n, seed=1):
    """n numbers in [-1, 1) from the linear congruential generator s <- 1103515245 s + 12345 mod 2^31."""
    out, s = [], seed
    for _ in range(n):
        s = (1103515245 * s + 12345) % 2**31
        out.append(2 * s / 2**31 - 1)
    return np.array(out)


def shade(v, levels=6):
    """The colour of a value v in [-1, 1]: series1 for positive values, series2 for negative, white near 0, in
    `levels` steps for each sign."""
    k = min(levels, round(abs(v) * levels))
    if k == 0:
        return None
    return tint("series1" if v > 0 else "series2", 1 - k / levels)


def heat(c, vals, m, x0=0.0, y0=0.0, size=1.0, levels=6, frame=True):
    """A heat map of the m by m array vals (row 0 at the top) in the square of side size at (x0, y0); vals is
    scaled by its largest absolute value. Each run of cells of a row with one shade is one rectangle."""
    big = max(abs(float(v)) for v in np.ravel(vals))
    h = size / m
    if frame:
        c.path([(x0, y0), (x0 + size, y0), (x0 + size, y0 + size), (x0, y0 + size)], color="muted", width=0.4,
               closed=True)
    for i in range(m):
        cols = [shade(float(vals[i][j]) / big, levels) for j in range(m)]
        j = 0
        while j < m:
            k = j
            while k + 1 < m and cols[k + 1] == cols[j]:
                k += 1
            if cols[j] is not None:
                xa, xb = x0 + j * h, x0 + (k + 1) * h
                ya, yb = y0 + size - (i + 1.02) * h, y0 + size - i * h
                c.path([(xa, ya), (xb, ya), (xb, yb), (xa, yb)], color=None, closed=True, fill=cols[j])
            j = k + 1
