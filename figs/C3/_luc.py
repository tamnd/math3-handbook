"""C3, Chapter 3, helpers for the figures of LU, pivoting and Cholesky: Wilkinson's matrix, elimination with
partial, rook and complete pivoting, Bunch-Kaufman pivoting that records its cases, refinement with LU in single
precision, and a helper that draws a matrix as a grid of shaded cells. They are Python copies of the programs of
examples/C3/lu."""

import numpy as np

ALPHA = (1 + 17 ** 0.5) / 8


def wilkinson(n):
    """W_n: 1 on the diagonal and in the last column, -1 below the diagonal, 0 elsewhere."""
    A = np.eye(n)
    for i in range(n):
        A[i, :i] = -1
        A[i, n - 1] = 1
    return A


def lu(A, piv="partial", dtype=float):
    """Elimination with the pivoting piv (partial, rook or complete) in the precision dtype. It returns the
    packed factors F (L below the diagonal, U on and above it), the row and column orders p and q with
    A[p][:, q] = L U, and the growth factor max |a_ij^(k)| / max |a_ij|."""
    A = np.array(A, dtype=dtype)
    n = len(A)
    p, q = np.arange(n), np.arange(n)
    m0 = np.abs(A).max()
    big = m0
    for k in range(n - 1):
        S = np.abs(A[k:, k:])
        if piv == "partial":
            r, c = k + int(np.argmax(S[:, 0])), k
        elif piv == "complete":
            i, j = np.unravel_index(int(np.argmax(S)), S.shape)
            r, c = k + int(i), k + int(j)
        elif piv == "rook":
            c, r = k, k + int(np.argmax(S[:, 0]))
            while True:
                c2 = k + int(np.argmax(np.abs(A[r, k:])))
                if abs(A[r, c2]) <= abs(A[r, c]):
                    break
                c = c2
                r2 = k + int(np.argmax(np.abs(A[k:, c])))
                if abs(A[r2, c]) <= abs(A[r, c]):
                    break
                r = r2
        else:
            raise ValueError(piv)
        A[[k, r]] = A[[r, k]]
        p[[k, r]] = p[[r, k]]
        A[:, [k, c]] = A[:, [c, k]]
        q[[k, c]] = q[[c, k]]
        A[k + 1:, k] /= A[k, k]
        A[k + 1:, k + 1:] -= np.outer(A[k + 1:, k], A[k, k + 1:])
        big = max(big, np.abs(A[k + 1:, k + 1:]).max())
    return A, p, q, float(big / m0)


def solve(F, p, q, b):
    """Solve A x = b with the factors of lu, in the precision of F, with the sums in the order of Factors.Solve."""
    n = len(F)
    t = F.dtype.type
    y = [t(v) for v in b[p]]
    for i in range(n):
        s = y[i]
        for j in range(i):
            s = t(s - t(F[i, j] * y[j]))
        y[i] = s
    for i in reversed(range(n)):
        s = y[i]
        for j in range(i + 1, n):
            s = t(s - t(F[i, j] * y[j]))
        y[i] = t(s / F[i, i])
    x = np.empty(n, dtype=F.dtype)
    x[q] = y
    return x


def growth(A, piv):
    return lu(A, piv)[3]


def bunch_kaufman_steps(A):
    """Bunch-Kaufman pivoting on the symmetric matrix A. It returns, for each step with lambda > 0, the triple
    (lambda / sigma, |a_kk| / lambda, case), with the cases 1 to 4 of def:luc-bunch-kaufman, and the growth
    factor."""
    A = np.array(A, dtype=float)
    n = len(A)
    m0 = np.abs(A).max()
    big = m0
    steps = []
    k = 0
    while k < n - 1:
        col = np.abs(A[k + 1:, k])
        lam = col.max()
        if lam == 0:
            k += 1
            continue
        r = k + 1 + int(np.argmax(col))
        off = np.abs(A[k:, r])
        off[r - k] = 0
        sigma = off.max()
        akk = abs(A[k, k])
        if akk >= ALPHA * lam:
            case = 1
        elif akk * sigma >= ALPHA * lam ** 2:
            case = 2
        elif abs(A[r, r]) >= ALPHA * sigma:
            case = 3
        else:
            case = 4
        steps.append((lam / sigma, akk / lam, case))
        if case == 3:
            swap(A, k, r)
        if case == 4:
            swap(A, k + 1, r)
            E = A[k:k + 2, k:k + 2]
            C = A[k + 2:, k:k + 2]
            W = C @ np.linalg.solve(E, C.T)
            A[k + 2:, k + 2:] -= (W + W.T) / 2
            A[k + 2:, k:k + 2] = 0
            A[k:k + 2, k + 2:] = 0
            if k + 2 < n:
                big = max(big, np.abs(A[k + 2:, k + 2:]).max())
            k += 2
        else:
            v = A[k + 1:, k].copy()
            A[k + 1:, k + 1:] -= np.outer(v, v) / A[k, k]
            A[k + 1:, k] = 0
            A[k, k + 1:] = 0
            big = max(big, np.abs(A[k + 1:, k + 1:]).max())
            k += 1
    return steps, float(big / m0)


def swap(A, i, j):
    """Exchange rows and columns i and j of the symmetric matrix A."""
    A[[i, j]] = A[[j, i]]
    A[:, [i, j]] = A[:, [j, i]]


def refine(A, b, x, steps):
    """Refinement with LU of partial pivoting in single precision and the residual in double precision. It
    returns the relative errors ||x_k - x||_inf / ||x||_inf for k = 0, ..., steps."""
    F, p, q, _ = lu(A, "partial", dtype=np.float32)
    xk = solve(F, p, q, b.astype(np.float32)).astype(float)
    errs = [np.abs(xk - x).max() / np.abs(x).max()]
    for _ in range(steps):
        r = b - A @ xk
        d = solve(F, p, q, r.astype(np.float32)).astype(float)
        xk = xk + d
        errs.append(np.abs(xk - x).max() / np.abs(x).max())
    return errs


def test_matrix(n, kappa, rng):
    """A = H1 diag(sigma) H2 with two random Householder reflections and singular values from 1 down to 1/kappa,
    spaced evenly on a log scale, as in TestRefine."""
    def house():
        v = rng.standard_normal(n)
        v /= np.linalg.norm(v)
        return np.eye(n) - 2 * np.outer(v, v)
    s = np.logspace(0, -np.log10(kappa), n)
    return house() @ np.diag(s) @ house()


def cells(c, rows, cols, shade, x0=0.0, y0=0.0, s=1.0, gap=0.08, values=None, size="footnotesize"):
    """Draw a rows by cols matrix as cells, row 0 at the top. shade(i, j) gives a colour name and a tint k, or None
    for a white cell. values(i, j) gives the text of a cell, or None."""
    for i in range(rows):
        for j in range(cols):
            x, y = x0 + j * s, y0 + (rows - 1 - i) * s
            sq = [(x, y), (x + s - gap, y), (x + s - gap, y + s - gap), (x, y + s - gap)]
            sh = shade(i, j)
            if sh is None:
                c.path(sq, color="muted", width=0.4, closed=True)
            else:
                c.region(sq, color=sh[0], k=sh[1], edge="muted", width=0.4)
            if values is not None:
                t = values(i, j)
                if t is not None:
                    c.label((x + (s - gap) / 2, y + (s - gap) / 2), t, pos="center", size=size, gap=0)
