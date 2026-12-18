"""C3, helpers of the figure programs of Chapter 11. They follow the Go functions of examples/C3/gmres: GMRES(m)
with modified Gram-Schmidt and Givens rotations, MINRES, BiCG, BiCGSTAB and QMR without look-ahead, the
convection-diffusion matrices, and the construction of a matrix with a prescribed residual curve. Each solver
starts from x0 = 0 and returns the list of residual norms, entry k after k steps."""

import math

import numpy as np

from _arn import lcg


def gmres(mv, b, m, maxmv, tol=1e-14):
    """GMRES(m) from x0 = 0: the residual norm |gamma_{k+1}| after each product with A, and x. A cycle ends after
    m products, at a breakdown, or when the residual is below tol ||b||."""
    n = len(b)
    x = np.zeros(n)
    r = b.copy()
    nb = np.linalg.norm(b)
    hist = [nb]
    used = 0
    while used < maxmv:
        beta = np.linalg.norm(r)
        V = np.zeros((n, m + 1))
        H = np.zeros((m + 1, m))
        cs, sn, g = np.zeros(m), np.zeros(m), np.zeros(m + 1)
        V[:, 0] = r / beta
        g[0] = beta
        k = 0
        for j in range(m):
            w = mv(V[:, j])
            used += 1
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
            hist.append(abs(g[k]))
            if abs(g[k]) <= tol * nb or hn == 0 or used >= maxmv:
                break
            V[:, j + 1] = w / hn
        y = np.linalg.solve(np.triu(H[:k, :k]), g[:k])
        x = x + V[:, :k] @ y
        r = b - mv(x)
        if abs(g[k]) <= tol * nb:
            break
    return np.array(hist), x


def first_below(h, t):
    """The first k with h[k] <= t h[0]."""
    return next(k for k, v in enumerate(h) if v <= t * h[0])


def _tri_ls(step, b, maxit, tol):
    """The short recurrence shared by MINRES and QMR: step(j) returns (v_j, upper, alpha, lower), the basis
    vector and column j of the tridiagonal matrix, and the solver applies the rotations to that column. It returns
    the quasi-residuals |g_k| and x_k = V_k y_k."""
    beta = np.linalg.norm(b)
    x = np.zeros(len(b))
    c0 = c1 = 1.0
    s0 = s1 = 0.0
    d1 = np.zeros(len(b))
    d2 = np.zeros(len(b))
    g = beta
    hist = [beta]
    for j in range(maxit):
        v, up, al, low = step(j)
        e2 = s0 * up
        t = c0 * up
        e1 = c1 * t + s1 * al
        dd = -s1 * t + c1 * al
        rr = math.hypot(dd, low)
        c, s = dd / rr, low / rr
        d = (v - e1 * d1 - e2 * d2) / rr
        x = x + c * g * d
        g = -s * g
        hist.append(abs(g))
        d2, d1 = d1, d
        c0, s0, c1, s1 = c1, s1, c, s
        if abs(g) <= tol * beta or low == 0:
            break
    return np.array(hist), x


def minres(mv, b, maxit, tol=1e-14):
    """MINRES for symmetric A: the Lanczos process with the rotations of GMRES on the tridiagonal T_k."""
    st = {"v": b / np.linalg.norm(b), "vold": np.zeros(len(b)), "bp": 0.0}

    def step(j):
        v = st["v"]
        w = mv(v) - st["bp"] * st["vold"]
        a = v @ w
        w = w - a * v
        bn = np.linalg.norm(w)
        out = (v, st["bp"], a, bn)
        st["vold"], st["bp"] = v, bn
        if bn > 0:
            st["v"] = w / bn
        return out

    return _tri_ls(step, b, maxit, tol)


def qmr(mv, mvt, b, maxit, tol=1e-14):
    """QMR without look-ahead: the Lanczos biorthogonalization with ||v_j|| = ||w_j|| = 1, then the rotations on
    the tridiagonal matrix. It returns the quasi-residuals |g_k| and x."""
    n = len(b)
    v = b / np.linalg.norm(b)
    st = {"v": v, "w": v.copy(), "vo": np.zeros(n), "wo": np.zeros(n), "delta": v @ v, "dold": 1.0,
          "rho": 0.0, "xi": 0.0}

    def step(j):
        v, w = st["v"], st["w"]
        up = st["xi"] * st["delta"] / st["dold"]
        down = st["rho"] * st["delta"] / st["dold"]
        av, atw = mv(v), mvt(w)
        al = (w @ av) / st["delta"]
        vt = av - al * v - up * st["vo"]
        wt = atw - al * w - down * st["wo"]
        rho, xi = np.linalg.norm(vt), np.linalg.norm(wt)
        st["vo"], st["wo"], st["v"], st["w"] = v, w, vt / rho, wt / xi
        st["dold"], st["delta"] = st["delta"], st["v"] @ st["w"]
        st["rho"], st["xi"] = rho, xi
        return v, up, al, rho

    return _tri_ls(step, b, maxit, tol)


def qmr_true(mv, mvt, b, kmax):
    """The true residual norms ||b - A x_k|| of QMR for k = 0, ..., kmax, by rerunning with maxit = k."""
    out = [np.linalg.norm(b)]
    for k in range(1, kmax + 1):
        _, x = qmr(mv, mvt, b, k, tol=0.0)
        out.append(np.linalg.norm(b - mv(x)))
    return np.array(out)


def bicg(mv, mvt, b, maxit, tol=1e-14):
    """BiCG from x0 = 0 with the shadow vector r~0 = r0; the residual norms ||r_k||."""
    x = np.zeros(len(b))
    r = b.copy()
    rt = r.copy()
    p, pt = r.copy(), rt.copy()
    rho = rt @ r
    hist = [np.linalg.norm(r)]
    for _ in range(maxit):
        q, qt = mv(p), mvt(pt)
        al = rho / (pt @ q)
        x = x + al * p
        r = r - al * q
        rt = rt - al * qt
        hist.append(np.linalg.norm(r))
        if hist[-1] <= tol * hist[0]:
            break
        rn = rt @ r
        be = rn / rho
        rho = rn
        p = r + be * p
        pt = rt + be * pt
    return np.array(hist), x


def bicgstab(mv, b, maxit, tol=1e-14):
    """BiCGSTAB from x0 = 0 with r^0 = r0; the residual norms after each step of two products."""
    x = np.zeros(len(b))
    r = b.copy()
    rh = r.copy()
    rho = al = om = 1.0
    v = np.zeros(len(b))
    p = np.zeros(len(b))
    hist = [np.linalg.norm(r)]
    for _ in range(maxit):
        rn = rh @ r
        be = (rn / rho) * (al / om)
        rho = rn
        p = r + be * (p - om * v)
        v = mv(p)
        al = rho / (rh @ v)
        s = r - al * v
        t = mv(s)
        om = (t @ s) / (t @ t)
        x = x + al * p + om * s
        r = s - om * t
        hist.append(np.linalg.norm(r))
        if hist[-1] <= tol * hist[0]:
            break
    return np.array(hist), x


def convdiff(N, w):
    """The products with A and A^T, where A is h^2 times the centered difference matrix of -u_xx - u_yy +
    w (u_x + u_y) on the N by N interior grid, h = 1/(N + 1): 4 on the diagonal, -1 - w h/2 to the previous
    point and -1 + w h/2 to the next point in each direction."""
    h = 1 / (N + 1)
    lo, hi = -1 - w * h / 2, -1 + w * h / 2

    def apply(x, lo, hi):
        X = x.reshape(N, N)
        Y = 4 * X
        Y[1:, :] += lo * X[:-1, :]
        Y[:-1, :] += hi * X[1:, :]
        Y[:, 1:] += lo * X[:, :-1]
        Y[:, :-1] += hi * X[:, 1:]
        return Y.ravel()

    return (lambda x: apply(x, lo, hi)), (lambda x: apply(x, hi, lo))


def orthonormal(n, seed):
    """An orthonormal n by n matrix: modified Gram-Schmidt on the columns of lcg(n * n, seed), column major."""
    M = lcg(n * n, seed).reshape(n, n).T.copy()
    for j in range(n):
        for i in range(j):
            M[:, j] -= (M[:, i] @ M[:, j]) * M[:, i]
        M[:, j] /= np.linalg.norm(M[:, j])
    return M


def any_curve(f, lam, W, c):
    """A matrix with eigenvalues lam and a right-hand side b on which GMRES has the residual norms f[0], ...,
    f[n-1] and then 0. Here b = W g with g_j^2 = f_{j-1}^2 - f_j^2, g_n = f_{n-1}, and A = W R K^{-1} W^T,
    where K = [g, c e_1, c^2 e_2, ..., c^{n-1} e_{n-1}] and R = [c e_1, ..., c^{n-1} e_{n-1}, -a_0 g -
    sum_i a_i c^i e_i]; the a_i are the coefficients of prod (z - lam_i). The scale c balances the companion
    matrix."""
    n = len(lam)
    g = np.array([math.sqrt(f[j - 1] ** 2 - f[j] ** 2) for j in range(1, n)] + [f[n - 1]])
    a = np.poly(lam)[::-1][:-1].real
    d = float(c) ** np.arange(1, n)
    R = np.zeros((n, n))
    R[np.arange(n - 1), np.arange(n - 1)] = d
    R[:, -1] = -a[0] * g
    R[:-1, -1] -= a[1:] * d
    K = np.zeros((n, n))
    K[:, 0] = g
    K[np.arange(n - 1), np.arange(1, n)] = d
    return W @ R @ np.linalg.inv(K) @ W.T, W @ g


def contours(xs, ys, F, level):
    """The polylines of F = level by marching squares on the grid F[i, j] = F(xs[j], ys[i]), joined at shared
    edge points."""
    segs = []

    def cut(p, q, fp, fq):
        t = (level - fp) / (fq - fp)
        return (round(p[0] + t * (q[0] - p[0]), 12), round(p[1] + t * (q[1] - p[1]), 12))

    for i in range(len(ys) - 1):
        for j in range(len(xs) - 1):
            cs = [(xs[j], ys[i]), (xs[j + 1], ys[i]), (xs[j + 1], ys[i + 1]), (xs[j], ys[i + 1])]
            fs = [F[i, j], F[i, j + 1], F[i + 1, j + 1], F[i + 1, j]]
            pts = [cut(cs[e], cs[(e + 1) % 4], fs[e], fs[(e + 1) % 4]) for e in range(4)
                   if (fs[e] < level) != (fs[(e + 1) % 4] < level)]
            if len(pts) == 2:
                segs.append(tuple(pts))
            elif len(pts) == 4:
                segs.append((pts[0], pts[1]))
                segs.append((pts[2], pts[3]))
    lines = []
    while segs:
        a, b = segs.pop()
        line = [a, b]
        grown = True
        while grown:
            grown = False
            for k, (p, q) in enumerate(segs):
                if p == line[-1] or q == line[-1]:
                    line.append(q if p == line[-1] else p)
                elif p == line[0] or q == line[0]:
                    line.insert(0, q if p == line[0] else p)
                else:
                    continue
                segs.pop(k)
                grown = True
                break
        lines.append(line)
    return lines


def fov_boundary(A, m=360):
    """Points on the boundary of the field of values of the real matrix A: for each angle t the top eigenvector x
    of the Hermitian part of e^{-it} A gives the point x* A x."""
    out = []
    for k in range(m):
        t = 2 * math.pi * k / m
        B = np.exp(-1j * t) * A
        H = (B + B.conj().T) / 2
        _, X = np.linalg.eigh(H)
        x = X[:, -1]
        out.append(complex(x.conj() @ A @ x))
    return out
