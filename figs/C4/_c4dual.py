"""C4, a helper of the figure programs of Chapter 4: a Python copy of SVM of examples/C4/dual, the dual of the
support vector machine solved by updates of pairs of multipliers."""

import math


def svm(a, y, C, tol=1e-12, sweeps=5000):
    """The soft-margin SVM by pairs of multipliers (as SVM in Go): for each pair (i, j), move lam_i by y_i t and
    lam_j by -y_j t, with t the exact maximizer of the dual along the pair, cut to the box [0, C]. Returns lam, w
    and beta, with beta the mean of y_k - <w, a_k> over the multipliers strictly inside the box. If there are none,
    beta is the midpoint of the bounds that the KKT conditions give."""
    n, dim = len(a), len(a[0])
    lam, w = [0.0] * n, [0.0] * dim

    def dot(u, v):
        return sum(p * q for p, q in zip(u, v))

    def box(l, s):
        return (-l, C - l) if s > 0 else (l - C, l)

    for _ in range(sweeps):
        moved = 0.0
        for i in range(n):
            for j in range(n):
                if i == j:
                    continue
                d = [p - q for p, q in zip(a[i], a[j])]
                eta = dot(d, d)
                if eta == 0:
                    continue
                gi, gj = 1 - y[i] * dot(w, a[i]), 1 - y[j] * dot(w, a[j])
                t = (y[i] * gi - y[j] * gj) / eta
                lo1, hi1 = box(lam[i], y[i])
                lo2, hi2 = box(lam[j], -y[j])
                t = min(max(t, max(lo1, lo2)), min(hi1, hi2))
                lam[i] += y[i] * t
                lam[j] -= y[j] * t
                w = [p + t * q for p, q in zip(w, d)]
                moved = max(moved, abs(t))
        if moved <= tol:
            break
    free = [k for k in range(n) if tol < lam[k] < C - tol]
    if free:
        return lam, w, sum(y[k] - dot(w, a[k]) for k in free) / len(free)
    lo = max((y[k] - dot(w, a[k]) for k in range(n) if (lam[k] <= tol) == (y[k] > 0)), default=-math.inf)
    hi = min((y[k] - dot(w, a[k]) for k in range(n) if (lam[k] <= tol) != (y[k] > 0)), default=math.inf)
    if lo == -math.inf or hi == math.inf:
        return lam, w, hi if lo == -math.inf else lo
    return lam, w, (lo + hi) / 2
