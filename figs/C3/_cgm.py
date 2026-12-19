"""C3, helpers of the figure programs of Chapter 12. They follow the Go functions of examples/C3/cg: conjugate
gradients from x_0 = 0 with the record of the step lengths and of the residual norms, with no reorthogonalization or
with full reorthogonalization of the residuals, the direct solution of the 5-point system by the sine transform,
CGLS and LSQR, the Chebyshev bound, and the spectrum of Strakos."""

import math

import numpy as np


def model_solve(m, b):
    """The solution of the 5-point system of the m by m grid by the sine transform S: x = S (S B S ./ L) S."""
    h = 1 / (m + 1)
    i = np.arange(1, m + 1)
    S = math.sqrt(2 * h) * np.sin(np.outer(i, i) * math.pi * h)
    c = 2 * np.cos(i * math.pi * h)
    L = 4 - c[:, None] - c[None, :]
    return (S @ ((S @ b.reshape(m, m) @ S) / L) @ S).ravel()


def model_kappa(m):
    """cot^2(pi h/2), h = 1/(m + 1), the condition number of the 5-point matrix."""
    return 1 / math.tan(math.pi / (2 * (m + 1))) ** 2


def sigma(kappa):
    r = math.sqrt(kappa)
    return (r - 1) / (r + 1)


def bound(kappa, k):
    """2/(sigma^k + sigma^-k)."""
    s = sigma(kappa) ** k
    return 2 * s / (1 + s * s)


def cg(mv, b, k, xs=None, full=False):
    """k steps of CG from x_0 = 0. Returns the energy norms ||x* - x_j||_A for j = 0, ..., k when xs = x* is
    given (else None), the step lengths alpha_j and the squared residual norms ||r_j||^2. With full = True each new
    residual is orthogonalized twice against the earlier normalized residuals."""
    x = np.zeros_like(b)
    r = b.copy()
    p = r.copy()
    rr = [r @ r]
    R = [r / math.sqrt(rr[0])]
    err, alpha = [], []
    for j in range(k + 1):
        if xs is not None:
            e = xs - x
            err.append(math.sqrt(max(e @ mv(e), 0.0)))
        if j == k or rr[j] == 0:
            break
        q = mv(p)
        a = rr[j] / (p @ q)
        alpha.append(a)
        x = x + a * p
        r = r - a * q
        if full:
            for _ in range(2):
                for v in R:
                    r = r - (v @ r) * v
        rr.append(r @ r)
        R.append(r / math.sqrt(rr[-1]))
        p = r + (rr[-1] / rr[-2]) * p
    return (np.array(err) if xs is not None else None), np.array(alpha), np.array(rr)


def lanczos_from_cg(alpha, rr):
    """The Lanczos matrix J_k from the CG coefficients, numbered from 0 as in the text: delta_{j+1} =
    1/alpha_j + beta_{j-1}/alpha_{j-1} on the diagonal and eta_{j+1} = sqrt(beta_j)/alpha_j beside it,
    with beta_j = ||r_{j+1}||^2/||r_j||^2."""
    k = len(alpha)
    beta = rr[1:k + 1] / rr[:k]
    d = 1 / alpha.copy()
    d[1:] += beta[:k - 1] / alpha[:k - 1]
    e = np.sqrt(beta[:k - 1]) / alpha[:k - 1]
    return np.diag(d) + np.diag(e, 1) + np.diag(e, -1)


def cgls(A, b, k):
    """k steps of CGLS on min ||b - A x|| from x_0 = 0; the iterates x_1, ..., x_k."""
    r = b.copy()
    s = A.T @ r
    x = np.zeros(A.shape[1])
    p = s.copy()
    g = s @ s
    xs = []
    for _ in range(k):
        q = A @ p
        a = g / (q @ q)
        x = x + a * p
        r = r - a * q
        s = A.T @ r
        g1 = s @ s
        p = s + (g1 / g) * p
        g = g1
        xs.append(x.copy())
    return xs


def lsqr(A, b, k):
    """k steps of LSQR on min ||b - A x|| from x_0 = 0; the iterates x_1, ..., x_k."""
    beta = np.linalg.norm(b)
    u = b / beta
    v = A.T @ u
    alpha = np.linalg.norm(v)
    v = v / alpha
    w = v.copy()
    x = np.zeros(A.shape[1])
    phib, rhob = beta, alpha
    xs = []
    for _ in range(k):
        u = A @ v - alpha * u
        beta = np.linalg.norm(u)
        u = u / beta
        v = A.T @ u - beta * v
        alpha = np.linalg.norm(v)
        v = v / alpha
        rho = math.hypot(rhob, beta)
        c, s = rhob / rho, beta / rho
        theta = s * alpha
        rhob = -c * alpha
        phi = c * phib
        phib = s * phib
        x = x + (phi / rho) * w
        w = v - (theta / rho) * w
        xs.append(x.copy())
    return xs


def strakos(n=48, l1=0.1, ln=100.0, rho=0.875):
    """The eigenvalues l1 + (i - 1)/(n - 1) (ln - l1) rho^(n - i), i = 1, ..., n, of Strakos."""
    i = np.arange(1, n + 1)
    return l1 + (i - 1) / (n - 1) * (ln - l1) * rho ** (n - i)


def first_below(h, t):
    """The first index j with h[j] < t."""
    return next(j for j, v in enumerate(h) if v < t)
