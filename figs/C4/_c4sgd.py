"""C4, Chapter 11, helpers of the figure programs c4-sgd-*: Python copies of the programs of examples/C4/stochastic
(the generator SplitMix64, the random least squares and logistic problems, the data of the mean example, and the
stochastic methods), so that the figures use the numbers of the Go tests. A run with the seed s draws its indices
from its own generator Rand(s); the Monte Carlo averages run many seeds side by side with VRand."""

import math

import numpy as np

MASK = (1 << 64) - 1
GOLDEN, MIX1, MIX2 = 0x9E3779B97F4A7C15, 0xBF58476D1CE4E5B9, 0x94D049BB133111EB


class Rand:
    """SplitMix64, as Rand in Go. Uniform() is a number in [-1, 1) from the top 53 bits of the next output, and
    Intn(n) is the index floor(n u) with u in [0, 1) from the same 53 bits."""

    def __init__(self, seed):
        self.s = seed

    def next(self):
        self.s = (self.s + GOLDEN) & MASK
        z = self.s
        z = ((z ^ (z >> 30)) * MIX1) & MASK
        z = ((z ^ (z >> 27)) * MIX2) & MASK
        return z ^ (z >> 31)

    def uniform(self):
        return 2 * (self.next() >> 11) / (1 << 53) - 1

    def intn(self, n):
        return int((self.next() >> 11) / (1 << 53) * n)


class VRand:
    """One SplitMix64 for each seed, advanced together: intn(n) returns one index for each run."""

    def __init__(self, seeds):
        self.s = np.array(seeds, dtype=np.uint64)

    def next(self):
        with np.errstate(over="ignore"):
            self.s = self.s + np.uint64(GOLDEN)
            z = self.s.copy()
            z = (z ^ (z >> np.uint64(30))) * np.uint64(MIX1)
            z = (z ^ (z >> np.uint64(27))) * np.uint64(MIX2)
            return z ^ (z >> np.uint64(31))

    def intn(self, n):
        return ((self.next() >> np.uint64(11)).astype(np.float64) / 2.0**53 * n).astype(np.int64)


def scales(d):
    """The column scales 1/(1 + j/3), j = 0, ..., d - 1, of RandomLeastSquares and RandomLogistic."""
    return [1 / (1 + j / 3) for j in range(d)]


def least_squares(n, sc, xo, noise, seed):
    """As RandomLeastSquares in Go: a_ij = Uniform() sc_j row by row, then b_i = <a_i, xo> + noise Uniform()."""
    r = Rand(seed)
    A = np.array([[r.uniform() * s for s in sc] for _ in range(n)])
    e = np.array([r.uniform() for _ in range(n)])
    return A, A @ np.array(xo) + noise * e


def logistic(n, sc, wo, noise, seed):
    """As RandomLogistic in Go: a_ij as in least_squares, y_i = sign(<a_i, wo> + noise Uniform()), with sign 0 = 1."""
    r = Rand(seed)
    A = np.array([[r.uniform() * s for s in sc] for _ in range(n)])
    e = np.array([r.uniform() for _ in range(n)])
    y = np.where(A @ np.array(wo) + noise * e >= 0, 1.0, -1.0)
    return A, y


def mean_data(n, seed):
    """The numbers a_i = Uniform() of the mean example, with their mean and their variance (1/n) sum (a_i - mean)^2."""
    r = Rand(seed)
    a = np.array([r.uniform() for _ in range(n)])
    m = float(np.mean(a))
    return a, m, float(np.mean((a - m) ** 2))


def ls_solution(A, b):
    """The minimizer x* of f(x) = (1/2n) ||Ax - b||^2, the Hessian H = A^T A / n, and f*."""
    n = A.shape[0]
    H = A.T @ A / n
    xs = np.linalg.solve(H, A.T @ b / n)
    r = A @ xs - b
    return xs, H, 0.5 * float(r @ r) / n


def ls_value(A, b, x):
    r = A @ x - b
    return 0.5 * float(r @ r) / A.shape[0]


def ls_runs(A, b, x0, step, K, seeds, at, average=False):
    """SGD on f(x) = (1/n) sum (1/2)(<a_i, x> - b_i)^2 for each seed, with the step step(k) at the step k = 0, 1, ...
    Returns the mean over the runs of f(x_k) - f* (or of f(xbar_k) - f*, xbar_k the average of x_1, ..., x_k) at the
    counts k in `at`."""
    xs, H, _ = ls_solution(A, b)
    v = VRand(seeds)
    X = np.tile(np.array(x0, dtype=float), (len(seeds), 1))
    S = np.zeros_like(X)
    out, want = {}, set(at)
    for k in range(K):
        i = v.intn(A.shape[0])
        a = A[i]
        res = np.einsum("rj,rj->r", a, X) - b[i]
        X = X - step(k) * a * res[:, None]
        S += X
        if k + 1 in want:
            E = (S / (k + 1) if average else X) - xs
            out[k + 1] = float(np.mean(0.5 * np.einsum("ri,ij,rj->r", E, H, E)))
    return out


def sigmoid(u):
    return 1 / (1 + np.exp(-u))


class LogReg:
    """f(x) = (1/n) sum_i log(1 + exp(-y_i <a_i, x>)) + (lam/2) ||x||^2, as Logistic in Go."""

    def __init__(self, A, y, lam):
        self.A, self.y, self.lam, self.n = A, y, lam, A.shape[0]

    def value(self, x):
        return float(np.mean(np.logaddexp(0, -self.y * (self.A @ x)))) + self.lam / 2 * float(x @ x)

    def grad(self, x):
        return self.A.T @ (-self.y * sigmoid(-self.y * (self.A @ x))) / self.n + self.lam * x

    def grad_i(self, x, i):
        a = self.A[i]
        return -self.y[i] * sigmoid(-self.y[i] * float(a @ x)) * a + self.lam * x

    def solve(self):
        """x* by 30 steps of Newton's method from 0."""
        x = np.zeros(self.A.shape[1])
        for _ in range(30):
            u = self.y * (self.A @ x)
            w = sigmoid(u) * sigmoid(-u)
            H = (self.A.T * w) @ self.A / self.n + self.lam * np.eye(len(x))
            x = x - np.linalg.solve(H, self.grad(x))
        return x

    def smooth(self):
        """L = ||A||^2/(4n) + lam for f, and Lmax = max ||a_i||^2/4 + lam for the f_i."""
        L = float(np.linalg.eigvalsh(self.A.T @ self.A / self.n)[-1]) / 4 + self.lam
        return L, float(np.max(np.sum(self.A**2, 1))) / 4 + self.lam


def gd_passes(P, x0, L, passes):
    """Gradient descent with the step 1/L: the values f(x_k) for k = 0, ..., passes (one pass per step)."""
    x, F = np.array(x0, dtype=float), []
    for _ in range(passes + 1):
        F.append(P.value(x))
        x = x - P.grad(x) / L
    return F


def sgd_passes(P, x0, alpha, passes, seed):
    """SGD with the constant step alpha: the values f(x) after each pass of n steps."""
    r, x, F = Rand(seed), np.array(x0, dtype=float), [P.value(np.array(x0, dtype=float))]
    for _ in range(passes):
        for _ in range(P.n):
            x = x - alpha * P.grad_i(x, r.intn(P.n))
        F.append(P.value(x))
    return F


def svrg(P, x0, eta, m, epochs, seed):
    """SVRG with the step eta and epochs of m inner steps, the snapshot being the last inner iterate. Returns the
    pairs (passes, f(snapshot)), with n + 2m gradients of the f_i for each epoch."""
    r, xt = Rand(seed), np.array(x0, dtype=float)
    out = [(0.0, P.value(xt))]
    for s in range(epochs):
        g = P.grad(xt)
        x = xt.copy()
        for _ in range(m):
            i = r.intn(P.n)
            x = x - eta * (P.grad_i(x, i) - P.grad_i(xt, i) + g)
        xt = x
        out.append(((s + 1) * (P.n + 2 * m) / P.n, P.value(xt)))
    return out


def first_pass(pairs, fstar, eps):
    """The first count of passes at which f - f* <= eps."""
    return next(p for p, v in pairs if v - fstar <= eps)


def adaptive_runs(A, b, method, p, K, seeds, at, eps=1e-8, beta1=0.9, beta2=0.999):
    """SGD ("sgd", step p), diagonal AdaGrad ("adagrad", step p) or Adam ("adam", step p with beta1, beta2) on
    f(x) = (1/n) sum (1/2)(<a_i, x> - b_i)^2 from x_0 = 0, one run for each seed. Returns the mean of f(x_k) - f* over
    the runs at the counts k in `at`, as TestAdaptive does in Go."""
    xs, H, _ = ls_solution(A, b)
    v = VRand(seeds)
    R, d = len(seeds), A.shape[1]
    X, G, M, V = (np.zeros((R, d)) for _ in range(4))
    out, want = {}, set(at)
    for k in range(K):
        i = v.intn(A.shape[0])
        a = A[i]
        g = a * (np.einsum("rj,rj->r", a, X) - b[i])[:, None]
        if method == "sgd":
            X = X - p * g
        elif method == "adagrad":
            G += g * g
            X = X - p * g / (np.sqrt(G) + eps)
        else:
            M = beta1 * M + (1 - beta1) * g
            V = beta2 * V + (1 - beta2) * g * g
            mh, vh = M / (1 - beta1 ** (k + 1)), V / (1 - beta2 ** (k + 1))
            X = X - p * mh / (np.sqrt(vh) + eps)
        if k + 1 in want:
            E = X - xs
            out[k + 1] = float(np.mean(0.5 * np.einsum("ri,ij,rj->r", E, H, E)))
    return out
