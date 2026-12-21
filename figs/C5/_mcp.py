"""C5, helpers of the figure programs of Chapter 12. They read the 1797 digits of 8 by 8 pixels of
examples/C5/data/digits8x8.csv and compute what the Go package examples/C5/complete computes: the sampling masks,
singular value thresholding, soft-impute along a path of penalties, alternating least squares, simulated matrices
of low rank, and robust principal components by the alternating direction method. The function cells draws a matrix
as coloured cells.

Random numbers come from SplitMix64 through the class Rng of _jll.py, which gives the stream of cluster.Rng in Go
bit for bit, so that both languages hide the same entries and draw the same simulated matrices."""

import numpy as np

from _eym import digits
from _jll import Rng
from mhb.figlib import tint

GRID_STEPS = 14      # the penalties lam_max 0.7^j, j = 1, ..., 14, of the path
RATIO = 0.7
TOL = 1e-9           # soft-impute stops when ||Z_new - Z||_F^2 <= TOL ||Z||_F^2
MAXIT = 2000


def mask(seed, shape, frac):
    """The observed entries: entry (i, j) is observed when the (i p + j + 1)-th uniform number of SplitMix64 with
    the seed is below frac, for p columns. The masks of one seed are nested in frac."""
    n, p = shape
    return Rng(seed).floats(n * p).reshape(n, p) < frac


def centre(X, M):
    """The means of the observed entries of each column, and X minus them."""
    mu = np.where(M, X, 0).sum(0) / M.sum(0)
    return mu, X - mu


def svt(A, lam):
    """D_lam(A) = U max(Sigma - lam, 0) V^T, its rank and its nuclear norm."""
    U, s, Vt = np.linalg.svd(A, full_matrices=False)
    t = np.maximum(s - lam, 0)
    k = int((t > 0).sum())
    return (U[:, :k] * t[:k]) @ Vt[:k], k, float(t.sum())


def objective(Y, M, Z, lam, nuc=None):
    """f(Z) = 1/2 ||P_Omega(Y - Z)||_F^2 + lam ||Z||_*."""
    if nuc is None:
        nuc = np.linalg.svd(Z, compute_uv=False).sum()
    return 0.5 * float(((Y - Z)[M] ** 2).sum()) + lam * nuc


def soft_impute(Y, M, lam, Z=None, tol=TOL, maxit=MAXIT, trace=False):
    """Soft-impute: Z <- D_lam(P_Omega(Y) + P_Omega^perp(Z)) from Z (zero by default) until the relative change is
    at most tol. Returns Z, the number of steps and its rank, and with trace the objective after each step."""
    if Z is None:
        Z = np.zeros_like(Y)
    objs = []
    for it in range(1, maxit + 1):
        Zn, k, nuc = svt(np.where(M, Y, Z), lam)
        if trace:
            objs.append(objective(Y, M, Zn, lam, nuc))
        d = float(((Zn - Z) ** 2).sum())
        z = float((Z ** 2).sum())
        Z = Zn
        if d <= tol * z:
            break
    return (Z, it, k, objs) if trace else (Z, it, k)


def lam_max(Y, M):
    """The largest singular value of P_Omega(Y): soft-impute gives 0 for every lam at or above it."""
    return float(np.linalg.svd(np.where(M, Y, 0), compute_uv=False)[0])


def grid(Y, M):
    """The penalties of the path."""
    top = lam_max(Y, M)
    return [top * RATIO ** j for j in range(1, GRID_STEPS + 1)]


def path(Y, M, lams):
    """Soft-impute along the penalties, each run started from the last solution. Returns the solutions."""
    Z, out = None, []
    for lam in lams:
        Z, _, _ = soft_impute(Y, M, lam, Z)
        out.append(Z)
    return out


def rel(A, B, sel):
    """||A - B|| / ||B|| over the entries sel."""
    return float(np.linalg.norm((A - B)[sel]) / np.linalg.norm(B[sel]))


def als(Y, M, k, lam, V, steps):
    """Alternating least squares for 1/2 ||P_Omega(Y - U V^T)||_F^2 + lam/2 (||U||_F^2 + ||V||_F^2) from V. Each half
    step solves one ridge regression for each row of U, then for each row of V. Returns U, V and the objective after
    each full step."""
    objs = []
    for _ in range(steps):
        U = ridge_rows(Y, M, V, lam)
        V = ridge_rows(Y.T, M.T, U, lam)
        R = np.where(M, Y - U @ V.T, 0)
        objs.append(0.5 * float((R ** 2).sum()) + 0.5 * lam * float((U ** 2).sum() + (V ** 2).sum()))
    return U, V, objs


def ridge_rows(Y, M, V, lam):
    """Row i of the result minimizes 1/2 sum over observed j of (Y_ij - u^T v_j)^2 + lam/2 ||u||^2."""
    k = V.shape[1]
    W = M.astype(float)
    G = (W @ (V[:, :, None] * V[:, None, :]).reshape(len(V), k * k)).reshape(-1, k, k) + lam * np.eye(k)
    b = (W * Y) @ V
    return np.linalg.solve(G, b[:, :, None])[:, :, 0]


def low_rank(seed, n, p, r):
    """A B^T with A (n by r) and B (p by r) of independent standard normal numbers, A first, row by row."""
    g = Rng(seed)
    A = g.normals(n * r).reshape(n, r)
    B = g.normals(p * r).reshape(p, r)
    return A @ B.T


def sparse_noise(seed, n, p, frac, size):
    """A matrix with about frac of its entries equal to +size or -size and the rest zero: entry (i, j) is nonzero when
    the (2(i p + j) + 1)-th uniform number is below frac, and its sign comes from the next one."""
    u = Rng(seed).floats(2 * n * p).reshape(n * p, 2)
    S = np.where(u[:, 0] < frac, np.where(u[:, 1] < 0.5, -size, size), 0.0)
    return S.reshape(n, p)


def rpca(Mx, lam=None, tol=1e-7, maxit=1000):
    """Principal component pursuit, minimize ||L||_* + lam ||S||_1 subject to L + S = Mx, by the alternating
    direction method with the fixed step mu = n p / (4 ||Mx||_1). Returns L, S and the number of steps."""
    n, p = Mx.shape
    if lam is None:
        lam = 1 / np.sqrt(max(n, p))
    mu = n * p / (4 * np.abs(Mx).sum())
    S = np.zeros_like(Mx)
    W = np.zeros_like(Mx)
    norm = np.linalg.norm(Mx)
    for it in range(1, maxit + 1):
        L, _, _ = svt(Mx - S + W / mu, 1 / mu)
        T = Mx - L + W / mu
        S = np.sign(T) * np.maximum(np.abs(T) - lam / mu, 0)
        R = Mx - L - S
        W = W + mu * R
        if np.linalg.norm(R) <= tol * norm:
            break
    return L, S, it


def cells(c, K, colour, x0, y0, side):
    """Draws the square matrix of keys K as cells in a square of the given side with lower left corner (x0, y0), row 0
    on top. A run of equal keys in a row is one rectangle, of the fill colour(key), or none when that is None."""
    n = K.shape[0]
    h = side / n
    for i in range(n):
        j = 0
        while j < n:
            k = j
            while k + 1 < n and K[i, k + 1] == K[i, j]:
                k += 1
            fill = colour(K[i, j])
            if fill is not None:
                ya, yb = y0 + side - (i + 1) * h, y0 + side - i * h
                c.polygon([(x0 + j * h, ya), (x0 + (k + 1) * h, ya), (x0 + (k + 1) * h, yb), (x0 + j * h, yb)],
                          fill=fill, color=None)
            j = k + 1
    c.polygon([(x0, y0), (x0 + side, y0), (x0 + side, y0 + side), (x0, y0 + side)], color="ink", width=0.4)


def signed(V, top, levels=4):
    """Keys -levels, ..., levels for the entries of V on the scale [-top, top]."""
    return np.clip(np.rint(V / top * levels), -levels, levels).astype(int)


def signed_colour(levels=4):
    """Positive keys in tints of the first series colour, negative ones in the second, zero blank."""
    def colour(q):
        if q == 0:
            return None
        return tint("series1" if q > 0 else "series2", 1 - 0.85 * abs(q) / levels)
    return colour


def digit_keys(x, m=None, levels=16):
    """Keys 0, ..., 16 for the grey levels of a digit, rounded and clipped, and -1 for the hidden pixels (m False)."""
    K = np.clip(np.rint(x), 0, levels).astype(int).reshape(8, 8)
    if m is not None:
        K[~m.reshape(8, 8)] = -1
    return K


def digit_colour(levels=16):
    """White for 0, black for 16, and a tint of the accent for a hidden pixel."""
    def colour(q):
        if q < 0:
            return tint("accent", 0.55)
        return None if q == 0 else tint("ink", 1 - q / levels)
    return colour


def digits_path(frac=0.5):
    """The digits, the mask with seed 12 of the fraction, the column means, the penalties and the path."""
    X, _ = digits()
    M = mask(12, X.shape, frac)
    mu, Y = centre(X, M)
    lams = grid(Y, M)
    return X, M, mu, Y, lams, path(Y, M, lams)
