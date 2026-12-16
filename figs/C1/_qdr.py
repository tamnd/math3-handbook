"""C1, helpers of the figure programs of Chapter 6. They follow the Go functions of examples/C1/quad: the closed
Newton-Cotes weights in exact fractions, the Bernoulli numbers, Gauss-Legendre nodes by Newton's method on the
three-term recurrence, the Clenshaw-Curtis weights from the cosine sum, and adaptive Simpson with a record of the
intervals it accepts."""

import math
from fractions import Fraction


def newton_cotes_weights(n):
    """The weights of the closed Newton-Cotes rule with the nodes 0, 1, ..., n on [0, n], as fractions."""
    m = n + 1
    A = [[Fraction(j) ** k for j in range(m)] + [Fraction(n ** (k + 1), k + 1)] for k in range(m)]
    for c in range(m):
        p = c
        while A[p][c] == 0:
            p += 1
        A[c], A[p] = A[p], A[c]
        for r in range(m):
            if r != c and A[r][c] != 0:
                q = A[r][c] / A[c][c]
                A[r] = [a - q * b for a, b in zip(A[r], A[c])]
    return [A[j][m] / A[j][j] for j in range(m)]


def bernoulli(m):
    """B_0, ..., B_m from sum_{j=0}^{k} C(k+1, j) B_j = 0."""
    B = [Fraction(1)]
    for k in range(1, m + 1):
        B.append(-sum(math.comb(k + 1, j) * B[j] for j in range(k)) / (k + 1))
    return B


def gauss_legendre(n):
    """Nodes (decreasing) and weights of the Gauss-Legendre rule with n nodes on [-1, 1]."""
    x, w = [0.0] * n, [0.0] * n
    for i in range((n + 1) // 2):
        z = math.cos(math.pi * (i + 0.75) / (n + 0.5))
        for _ in range(100):
            p0, p1 = 1.0, z
            for k in range(1, n):
                p0, p1 = p1, ((2 * k + 1) * z * p1 - k * p0) / (k + 1)
            dp = n * (z * p1 - p0) / (z * z - 1)
            dz = p1 / dp
            z -= dz
            if abs(dz) < 1e-16:
                break
        p0, p1 = 1.0, z
        for k in range(1, n):
            p0, p1 = p1, ((2 * k + 1) * z * p1 - k * p0) / (k + 1)
        dp = n * (z * p1 - p0) / (z * z - 1)
        x[i], x[n - 1 - i] = z, -z
        w[i] = w[n - 1 - i] = 2 / ((1 - z * z) * dp * dp)
    return x, w


def gauss(f, a, b, n):
    x, w = gauss_legendre(n)
    return (b - a) / 2 * sum(wi * f((a + b) / 2 + (b - a) / 2 * xi) for xi, wi in zip(x, w))


def cc_weights(n):
    """The Clenshaw-Curtis weights for the points cos(j pi/n), j = 0, ..., n, n even."""
    w = []
    for j in range(n + 1):
        s = 1.0
        for k in range(1, n // 2 + 1):
            b = 1.0 if 2 * k == n else 2.0
            s -= b / (4 * k * k - 1) * math.cos(2 * k * j * math.pi / n)
        w.append(2 * s / n)
    w[0] /= 2
    w[n] /= 2
    return w


def clenshaw_curtis(f, n):
    return sum(wj * f(math.cos(j * math.pi / n)) for j, wj in enumerate(cc_weights(n)))


def adaptive_simpson(f, a, b, tol, depth=50):
    """Returns the result, the number of values of f, and the list of accepted intervals."""
    fa, fm, fb = f(a), f((a + b) / 2), f(b)
    state = {"calls": 3, "intervals": []}

    def rec(a, b, fa, fm, fb, whole, tol, depth):
        m = (a + b) / 2
        lm, rm = f((a + m) / 2), f((m + b) / 2)
        state["calls"] += 2
        left = (m - a) / 6 * (fa + 4 * lm + fm)
        right = (b - m) / 6 * (fm + 4 * rm + fb)
        diff = left + right - whole
        if depth <= 0 or abs(diff) <= 15 * tol:
            state["intervals"].append((a, b))
            return left + right + diff / 15
        return rec(a, m, fa, lm, fm, left, tol / 2, depth - 1) + rec(m, b, fm, rm, fb, right, tol / 2, depth - 1)

    r = rec(a, b, fa, fm, fb, (b - a) / 6 * (fa + 4 * fm + fb), tol, depth)
    return r, state["calls"], state["intervals"]
