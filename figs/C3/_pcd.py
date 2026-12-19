"""C3, helpers of the figure programs of Chapter 13. They follow the Go functions of examples/C3/precond: sparse
matrices as lists of rows (dictionaries from columns to values), the 5-point matrix and the centered
convection-diffusion matrix of the m by m grid, incomplete LU by levels of fill (IC(0) and ILU(0) at level 0,
the exact factors at a large level), its modified form, ILUT by a drop tolerance, the SSOR and Jacobi
preconditioners, preconditioned CG, flexible GMRES, the sparse approximate inverse, and the saddle point example.
Each solver starts from x0 = 0 and returns the relative residual norms, entry k after k steps."""

import heapq
import math

import numpy as np


def grid(m, lo=-1.0, hi=-1.0):
    """The matrix of the m by m grid, points numbered row by row: 4 on the diagonal, lo to the previous point and
    hi to the next point in each direction. lo = hi = -1 gives the 5-point matrix."""
    rows = []
    for v in range(m * m):
        i, j = divmod(v, m)
        r = {}
        if i > 0:
            r[v - m] = lo
        if j > 0:
            r[v - 1] = lo
        r[v] = 4.0
        if j < m - 1:
            r[v + 1] = hi
        if i < m - 1:
            r[v + m] = hi
        rows.append(r)
    return rows


def convdiff(m, w):
    """h^2 times the centered difference matrix of -u_xx - u_yy + w (u_x + u_y), h = 1/(m + 1)."""
    h = 1 / (m + 1)
    return grid(m, -1 - w * h / 2, -1 + w * h / 2)


def nnz(rows):
    return sum(len(r) for r in rows)


def dense(rows):
    n = len(rows)
    A = np.zeros((n, n))
    for i, r in enumerate(rows):
        for j, a in r.items():
            A[i, j] = a
    return A


def matvec(rows):
    """The product with the matrix, as a function, through coordinate arrays."""
    n = len(rows)
    I = np.array([i for i, r in enumerate(rows) for _ in r], dtype=int)
    J = np.array([j for r in rows for j in r], dtype=int)
    V = np.array([a for r in rows for a in r.values()])
    return lambda x: np.bincount(I, V * x[J], minlength=n)


def ilu(A, level=0, tol=None, modified=False):
    """Incomplete LU of A in the IKJ order. Row i is eliminated by the rows k < i of U in increasing k. With tol None
    a fill entry is kept if its level, lev(k, i) + lev(k, j) + 1, is at most level; the entries of A have level 0.
    With a tolerance an entry of row i is dropped if it is below tol ||a_i||_2. With modified the dropped fill is
    added to the diagonal, so that L U and A have the same row sums. Returns L (unit lower, strict part) and U."""
    n = len(A)
    L, U, LEV = [None] * n, [None] * n, [None] * n
    for i in range(n):
        w = dict(A[i])
        lev = {j: 0 for j in w}
        tau = None if tol is None else tol * math.sqrt(sum(a * a for a in A[i].values()))
        heap = [j for j in w if j < i]
        heapq.heapify(heap)
        dropped = 0.0
        done = set()
        while heap:
            k = heapq.heappop(heap)
            if k in done:
                continue
            done.add(k)
            lik = w[k] / U[k][k]
            if tau is not None and abs(lik) < tau:
                del w[k]
                continue
            w[k] = lik
            for j, u in U[k].items():
                if j <= k:
                    continue
                f = -lik * u
                if j in w:
                    w[j] += f
                    lev[j] = min(lev[j], lev[k] + LEV[k][j] + 1)
                elif tol is None and lev[k] + LEV[k][j] + 1 > level:
                    dropped += f
                else:
                    w[j] = f
                    lev[j] = lev[k] + LEV[k][j] + 1
                    if j < i:
                        heapq.heappush(heap, j)
        if tau is not None:
            for j in [j for j in w if j != i and abs(w[j]) < tau]:
                del w[j]
        if modified:
            w[i] += dropped
        L[i] = {j: a for j, a in w.items() if j < i}
        U[i] = {j: a for j, a in w.items() if j >= i}
        LEV[i] = {j: lev.get(j, 0) for j in U[i]}
    return L, U


def lu_solve(L, U):
    """The function r -> (L U)^-1 r, by forward and back substitution."""
    n = len(L)
    Li = [(list(r.keys()), np.array(list(r.values()))) for r in L]
    Ui = [([j for j in r if j > i], np.array([a for j, a in r.items() if j > i]), r[i]) for i, r in enumerate(U)]

    def solve(r):
        y = np.array(r, dtype=float)
        for i in range(n):
            js, a = Li[i]
            if js:
                y[i] -= a @ y[js]
        for i in range(n - 1, -1, -1):
            js, a, d = Ui[i]
            if js:
                y[i] -= a @ y[js]
            y[i] /= d
        return y

    return solve


def jacobi(A):
    d = np.array([r[i] for i, r in enumerate(A)])
    return lambda r: r / d


def ssor(A, omega):
    """r -> M^-1 r for M = (D - omega L) D^-1 (D - omega L^T) / (omega (2 - omega)), A = D - L - L^T."""
    n = len(A)
    d = np.array([r[i] for i, r in enumerate(A)])
    lo = [([j for j in r if j < i], np.array([a for j, a in r.items() if j < i])) for i, r in enumerate(A)]
    up = [([j for j in r if j > i], np.array([a for j, a in r.items() if j > i])) for i, r in enumerate(A)]

    def solve(r):
        y = omega * (2 - omega) * np.array(r, dtype=float)
        for i in range(n):
            js, a = lo[i]
            y[i] = (y[i] - omega * (a @ y[js] if js else 0.0)) / d[i]
        y = d * y
        for i in range(n - 1, -1, -1):
            js, a = up[i]
            y[i] = (y[i] - omega * (a @ y[js] if js else 0.0)) / d[i]
        return y

    return solve


def pcg(mv, b, minv, tol, maxit, coef=None):
    """Preconditioned CG from x0 = 0: the relative residual norms ||r_k|| / ||b|| and x. If coef is a list, the
    pairs (alpha_k, beta_k) are appended to it."""
    x = np.zeros(len(b))
    r = b.copy()
    z = minv(r)
    p = z.copy()
    rz = r @ z
    nb = np.linalg.norm(b)
    hist = [1.0]
    while hist[-1] > tol and len(hist) <= maxit:
        q = mv(p)
        a = rz / (p @ q)
        x += a * p
        r -= a * q
        hist.append(np.linalg.norm(r) / nb)
        z = minv(r)
        rz, old = r @ z, rz
        p = z + (rz / old) * p
        if coef is not None:
            coef.append((a, rz / old))
    return np.array(hist), x


def factor_dense(L, U):
    """The product L U of an incomplete factor, dense, with the unit diagonal of L."""
    return (np.eye(len(L)) + dense(L)) @ dense(U)


def ssor_dense(A, omega):
    """M = (D - omega L) D^-1 (D - omega L^T) / (omega (2 - omega)) for A = D - L - L^T, dense."""
    D = dense(A)
    d = np.diag(D)
    lo = np.diag(d) + omega * np.tril(D, -1)
    return lo @ (lo.T / d[:, None]) / (omega * (2 - omega))


def kappa(D, M):
    """kappa(M^-1 A) for dense symmetric positive definite D = A and M: the extreme eigenvalues of
    C^-1 A C^-T, M = C C^T."""
    C = np.linalg.cholesky((M + M.T) / 2)
    Ci = np.linalg.solve(C, np.eye(len(D)))
    ev = np.linalg.eigvalsh(Ci @ D @ Ci.T)
    return ev[-1] / ev[0]


def fgmres(mv, b, prec, tol, maxit):
    """Flexible GMRES from x0 = 0 without restarts: z_j = prec(j, v_j) may change with j, x_k = Z_k y_k. With a
    fixed preconditioner this is right preconditioned GMRES. Returns the relative residual norms and x."""
    n = len(b)
    nb = np.linalg.norm(b)
    V = np.zeros((n, maxit + 1))
    Z = np.zeros((n, maxit))
    H = np.zeros((maxit + 1, maxit))
    cs, sn, g = np.zeros(maxit), np.zeros(maxit), np.zeros(maxit + 1)
    V[:, 0] = b / nb
    g[0] = nb
    hist = [1.0]
    k = 0
    for j in range(maxit):
        Z[:, j] = prec(j, V[:, j])
        w = mv(Z[:, j])
        for i in range(j + 1):
            H[i, j] = V[:, i] @ w
            w = w - H[i, j] * V[:, i]
        hn = np.linalg.norm(w)
        H[j + 1, j] = hn
        for i in range(j):
            a, c = H[i, j], H[i + 1, j]
            H[i, j], H[i + 1, j] = cs[i] * a + sn[i] * c, -sn[i] * a + cs[i] * c
        rr = math.hypot(H[j, j], hn)
        cs[j], sn[j] = H[j, j] / rr, hn / rr
        H[j, j], H[j + 1, j] = rr, 0.0
        g[j + 1], g[j] = -sn[j] * g[j], cs[j] * g[j]
        k = j + 1
        hist.append(abs(g[k]) / nb)
        if hist[-1] <= tol or hn == 0:
            break
        V[:, j + 1] = w / hn
    y = np.linalg.solve(np.triu(H[:k, :k]), g[:k])
    return np.array(hist), Z[:, :k] @ y


def first_below(h, t):
    """The first k with h[k] <= t."""
    return next(k for k, v in enumerate(h) if v <= t)


def spai(A):
    """The sparse approximate inverse on the pattern of A: column j of M minimizes ||A m_j - e_j||_2 over the vectors
    with nonzeros in the pattern of column j of A. Returns M as a dense array."""
    n = len(A)
    D = dense(A)
    M = np.zeros((n, n))
    for j in range(n):
        J = np.nonzero(D[:, j])[0]
        I = np.nonzero(np.any(D[:, J] != 0, axis=1))[0]
        e = (I == j).astype(float)
        M[J, j] = np.linalg.lstsq(D[np.ix_(I, J)], e, rcond=None)[0]
    return M


def saddle(n, m):
    """The saddle point example: A = tridiag(-1, 4, -1) of order n and B of size m by n with b_ij = sin(i j),
    counting from 1. Returns K = [[A, B^T], [B, 0]] and P = diag(A, B A^-1 B^T)."""
    A = 4 * np.eye(n) - np.eye(n, k=1) - np.eye(n, k=-1)
    B = np.array([[math.sin(i * j) for j in range(1, n + 1)] for i in range(1, m + 1)])
    K = np.block([[A, B.T], [B, np.zeros((m, m))]])
    P = np.block([[A, np.zeros((n, m))], [np.zeros((m, n)), B @ np.linalg.solve(A, B.T)]])
    return K, P
