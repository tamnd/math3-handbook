"""C3, helpers shared by the figure programs of C3: axes in powers of ten, and Python copies of the programs of
examples/C3/mat, examples/C3/norms and examples/C3/fpa (Gaussian elimination with partial pivoting, the inverse,
the 1 and inf norms, the exact inverse in rational arithmetic, rounding to a binary format, and the variance)."""

import math
from fractions import Fraction

U = 2.0 ** -53


def pow10(k):
    """The label of the tick at 10^k."""
    if k == 0:
        return "1"
    if k == 1:
        return "10"
    return f"10^{{{k}}}"


def logaxes(c, x0, x1, y0, y1, xlabel="", ylabel="", xticks=None, yticks=None, xlog=True, ylog=True, grid=True,
            xticklabels=None, yticklabels=None, over=0.3):
    """Axes over [x0, x1] x [y0, y1] in the units of the plot. On a log axis the unit is log10 of the value, the
    ticks are whole powers and the labels are 10^k."""
    xt = list(xticks) if xticks is not None else list(range(int(x0), int(x1) + 1))
    yt = list(yticks) if yticks is not None else list(range(int(y0), int(y1) + 1))
    xl = xticklabels or ([pow10(k) for k in xt] if xlog else None)
    yl = yticklabels or ([pow10(k) for k in yt] if ylog else None)
    c.axes(x0, x1, y0, y1, xlabel=xlabel, ylabel=ylabel, xticks=xt, yticks=yt, xticklabels=xl, yticklabels=yl,
           origin=(x0, y0), zero="", grid=grid, over=over)


def norm_inf(A):
    """The largest row sum of |A|; it works for floats and for Fractions."""
    return max(sum(abs(v) for v in row) for row in A)


def matmul(A, B):
    return [[sum(A[i][k] * B[k][j] for k in range(len(B))) for j in range(len(B[0]))] for i in range(len(A))]


def inverse(A):
    """A^-1 by Gaussian elimination with partial pivoting, as mat.Factor and LU.Inverse: the same operations in
    the same order, so the same rounding errors."""
    n = len(A)
    F = [list(map(float, r)) for r in A]
    p = list(range(n))
    for k in range(n):
        r = max(range(k, n), key=lambda i: (abs(F[i][k]), -i))
        if F[r][k] == 0:
            raise ZeroDivisionError("singular")
        F[k], F[r] = F[r], F[k]
        p[k], p[r] = p[r], p[k]
        for i in range(k + 1, n):
            l = F[i][k] / F[k][k]
            F[i][k] = l
            if l != 0:
                for j in range(k + 1, n):
                    F[i][j] -= l * F[k][j]
    X = [[0.0] * n for _ in range(n)]
    for c in range(n):
        x = [0.0] * n
        for i in range(n):
            s = 1.0 if p[i] == c else 0.0
            for j in range(i):
                s -= F[i][j] * x[j]
            x[i] = s
        for i in range(n - 1, -1, -1):
            s = x[i]
            for j in range(i + 1, n):
                s -= F[i][j] * x[j]
            x[i] = s / F[i][i]
        for i in range(n):
            X[i][c] = x[i]
    return X


def inverse_exact(A):
    """The exact inverse of a matrix of Fractions by Gauss-Jordan elimination."""
    n = len(A)
    a = [list(map(Fraction, r)) + [Fraction(int(i == j)) for j in range(n)] for i, r in enumerate(A)]
    for k in range(n):
        p = next(i for i in range(k, n) if a[i][k] != 0)
        a[k], a[p] = a[p], a[k]
        piv = a[k][k]
        a[k] = [v / piv for v in a[k]]
        for i in range(n):
            if i != k and a[i][k] != 0:
                f = a[i][k]
                a[i] = [x - f * y for x, y in zip(a[i], a[k])]
    return [r[n:] for r in a]


def kappa_inf(A):
    return norm_inf(A) * norm_inf(inverse(A))


def kappa_inf_exact(A):
    return norm_inf(A) * norm_inf(inverse_exact(A))


def skeel(A):
    """cond(A) = || |A^-1| |A| ||_inf."""
    X = inverse(A)
    return norm_inf(matmul([[abs(v) for v in r] for r in X], [[abs(v) for v in r] for r in A]))


def equilibrate(A):
    """D A with D = diag(1 / (|A| e)_i): every row of |DA| sums to 1."""
    return [[v / sum(abs(w) for w in r) for v in r] for r in A]


def hilbert(n, exact=False):
    if exact:
        return [[Fraction(1, i + j + 1) for j in range(n)] for i in range(n)]
    return [[1.0 / (i + j + 1) for j in range(n)] for i in range(n)]


def round_format(x, p, emin, emax, rng=None):
    """x rounded to the binary format with p bits and the normal exponents emin to emax, as Format.Round (to
    nearest, ties to even) or, with a random.Random rng, as Format.RoundStochastic."""
    if x == 0 or math.isinf(x) or math.isnan(x):
        return x
    e = math.frexp(abs(x))[1] - 1
    q = math.ldexp(1.0, max(e, emin) - p + 1)
    if rng is None:
        r = round(x / q) * q  # Python's round() rounds ties to even
    else:
        lo = math.floor(x / q)
        r = (lo + (1 if rng.random() < x / q - lo else 0)) * q
    if abs(r) > math.ldexp(2 - math.ldexp(1.0, 1 - p), emax):
        return math.copysign(math.inf, x)
    return r


HALF = (11, -14, 15)
BFLOAT16 = (8, -126, 127)


def one_pass(x):
    """The variance by (sum x_i^2 - n m^2)/(n - 1), as fpa.OnePass."""
    s = q = 0.0
    for v in x:
        s += v
        q += v * v
    n = float(len(x))
    m = s / n
    return (q - n * m * m) / (n - 1)


def two_pass(x):
    n = float(len(x))
    s = 0.0
    for v in x:
        s += v
    m = s / n
    q = 0.0
    for v in x:
        q += (v - m) * (v - m)
    return q / (n - 1)


def welford(x):
    m = s = 0.0
    for k, v in enumerate(x):
        d = v - m
        m += d / (k + 1)
        s += d * (v - m)
    return s / (len(x) - 1)


def lu_factor(A):
    """The factors of PA = LU by partial pivoting, as mat.Factor: the multipliers below the diagonal of F, U on and
    above it, and the permutation p."""
    n = len(A)
    F = [list(map(float, r)) for r in A]
    p = list(range(n))
    for k in range(n):
        r = max(range(k, n), key=lambda i: (abs(F[i][k]), -i))
        F[k], F[r] = F[r], F[k]
        p[k], p[r] = p[r], p[k]
        for i in range(k + 1, n):
            l = F[i][k] / F[k][k]
            F[i][k] = l
            if l != 0:
                for j in range(k + 1, n):
                    F[i][j] -= l * F[k][j]
    return F, p


def lu_solve(F, p, b):
    n = len(F)
    x = [0.0] * n
    for i in range(n):
        s = b[p[i]]
        for j in range(i):
            s -= F[i][j] * x[j]
        x[i] = s
    for i in range(n - 1, -1, -1):
        s = x[i]
        for j in range(i + 1, n):
            s -= F[i][j] * x[j]
        x[i] = s / F[i][i]
    return x


def matvec(A, x):
    out = []
    for r in A:
        s = 0.0
        for a, v in zip(r, x):
            s += a * v
        out.append(s)
    return out


def backward_errors(A, y, b):
    """The normwise backward error eta in the inf-norm and the componentwise backward error omega of y, as
    fpa.NormwiseBackwardError and fpa.ComponentwiseBackwardError."""
    Ay = matvec(A, y)
    r = [bi - v for bi, v in zip(b, Ay)]
    eta = max(map(abs, r)) / (norm_inf(A) * max(map(abs, y)) + max(map(abs, b)))
    den = matvec([[abs(v) for v in row] for row in A], [abs(v) for v in y])
    omega = 0.0
    for ri, d, bi in zip(r, den, b):
        if ri != 0:
            omega = max(omega, abs(ri) / (d + abs(bi)))
    return eta, omega
