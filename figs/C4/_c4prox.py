"""C4, Chapter 10, helpers of the figure programs c4-prox-*: Python copies of the programs of examples/C4/proximal
(the generator SplitMix64, the random lasso and the consensus problem, soft thresholding, ISTA, FISTA with adaptive
restart, ADMM and the lasso path), so that the figures use the numbers of the Go tests."""

import math

import numpy as np

MASK = (1 << 64) - 1


class Rand:
    """SplitMix64, as Rand in Go: Uniform() is a number in [-1, 1) from the top 53 bits of the next output."""

    def __init__(self, seed):
        self.s = seed

    def uniform(self):
        self.s = (self.s + 0x9E3779B97F4A7C15) & MASK
        z = self.s
        z = ((z ^ (z >> 30)) * 0xBF58476D1CE4E5B9) & MASK
        z = ((z ^ (z >> 27)) * 0x94D049BB133111EB) & MASK
        z ^= z >> 31
        return 2 * (z >> 11) / (1 << 53) - 1


def soft(v, lam):
    """Soft thresholding S_lam(v) = sign(v) max(|v| - lam, 0), entry by entry."""
    return np.sign(v) * np.maximum(np.abs(v) - lam, 0.0)


def random_lasso(m, n, k, frac, seed):
    """As RandomLasso in Go: A = Uniform()/sqrt(m) row by row, x° = (1, -1, 1, ...) at the positions 0, n/k, ...,
    b = A x° + 0.01 e, lam = frac ||A^T b||_inf."""
    r = Rand(seed)
    A = np.array([[r.uniform() / math.sqrt(m) for _ in range(n)] for _ in range(m)])
    xo = np.zeros(n)
    for j in range(k):
        xo[j * (n // k)] = 1 - 2 * (j % 2)
    b = A @ xo
    b = b + 0.01 * np.array([r.uniform() for _ in range(m)])
    lam = frac * float(np.max(np.abs(A.T @ b)))
    return A, b, lam, xo


def squared_norm(A):
    """||A||^2 by 500 steps of the power method on A^T A from the vector of ones, as SquaredNorm in Go."""
    v = np.ones(A.shape[1])
    s = 0.0
    for _ in range(500):
        w = A.T @ (A @ v)
        s = np.linalg.norm(w) / np.linalg.norm(v)
        v = w / np.linalg.norm(w)
    return float(s)


def value(A, b, lam, x):
    r = A @ x - b
    return 0.5 * float(r @ r) + lam * float(np.sum(np.abs(x)))


def step(A, b, lam, y, L):
    return soft(y - A.T @ (A @ y - b) / L, lam / L)


def ista(A, b, lam, x0, L, n):
    x, F = x0.copy(), [value(A, b, lam, x0)]
    for _ in range(n):
        x = step(A, b, lam, x, L)
        F.append(value(A, b, lam, x))
    return x, F


def fista(A, b, lam, x0, L, n, restart=False):
    x, y, t, F, rs = x0.copy(), x0.copy(), 1.0, [value(A, b, lam, x0)], []
    for k in range(n):
        nxt = step(A, b, lam, y, L)
        fn = value(A, b, lam, nxt)
        if restart and fn > F[-1]:
            rs.append(k)
            t, y = 1.0, nxt.copy()
        else:
            tn = (1 + math.sqrt(1 + 4 * t * t)) / 2
            y = nxt + (t - 1) / tn * (nxt - x)
            t = tn
        x = nxt
        F.append(fn)
    return x, F, rs


def first_below(F, fstar, eps):
    return next(k for k, v in enumerate(F) if v - fstar <= eps)


def random_consensus(N, m, n, seed):
    """As RandomConsensus in Go: N blocks, A_i (m x n) then b_i, with entries Uniform()."""
    r = Rand(seed)
    blocks = []
    for _ in range(N):
        A = np.array([[r.uniform() for _ in range(n)] for _ in range(m)])
        b = np.array([r.uniform() for _ in range(m)])
        blocks.append((A, b))
    return blocks


def consensus_admm(blocks, rho, n):
    """Consensus ADMM in scaled form from z = u_i = 0, as Consensus.ADMM in Go. Returns z and the residuals
    r_k = ||(x_i - z)_i|| and s_k = rho sqrt(N) ||z_k - z_{k-1}||."""
    N, nv = len(blocks), blocks[0][0].shape[1]
    z, u = np.zeros(nv), [np.zeros(nv) for _ in blocks]
    R, S = [], []
    for _ in range(n):
        zold = z
        xs = [np.linalg.solve(A.T @ A + rho * np.eye(nv), A.T @ b + rho * (zold - u[i])) for i, (A, b) in
              enumerate(blocks)]
        z = sum(xs[i] + u[i] for i in range(N)) / N
        rp = 0.0
        for i in range(N):
            d = xs[i] - z
            u[i] = u[i] + d
            rp += float(d @ d)
        R.append(math.sqrt(rp))
        S.append(rho * math.sqrt(N) * float(np.linalg.norm(z - zold)))
    return z, R, S


def first_both(R, S, eps):
    return next(k + 1 for k in range(len(R)) if R[k] <= eps and S[k] <= eps)
