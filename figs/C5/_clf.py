"""C5, helpers of the figure programs of Chapter 5. They compute what the Go package examples/C5/classify computes:
the split of the tumours of Chapter 11, the penguins, the split of the digits, simulated Gaussian classes, linear and
quadratic discriminant analysis, Fisher's directions, the logistic model by IRLS and by gradient ascent, the
multinomial logistic model by Newton's method, the k-nearest-neighbour rule and ROC curves.

Random numbers come from the generator SplitMix64 through the class Rng of _kmc.py, the stream of cluster.Rng in Go,
so the simulated points and the splits are the same in both languages."""

import numpy as np

from _kmc import Rng, mark, penguins, read
from _krn import TUMOUR_SEED, chain, contour, shuffle

BAYES_SEED, CONIC_SEED, SEP_SEED, KNN_SEED, DIGIT_SEED = 20260501, 20260502, 20260503, 20260504, 20260505
CONIC_TEST_SEED, KNN_TEST_SEED = 20260602, 20260604
CONIC_MEANS, CONIC_CHOLS = [(0, 0), (2, 1)], [np.eye(2), np.array([[1.6, 0], [1.2, 0.6]])]
SEP_MEANS, SEP_CHOLS = [(0, 0), (2, 2)], [0.5 * np.eye(2), 0.5 * np.eye(2)]
KNN_MEANS, KNN_CHOLS = [(0, 0), (1.5, 1.5)], [np.eye(2), np.eye(2)]

__all__ = ["Rng", "mark", "chain", "contour"]


def wdbc(all_cols=False):
    """The 569 tumours: the 10 mean measurements (or all 30), the labels 1 malignant and 0 benign, and the names."""
    h, rows = read("wdbc.csv")
    cols = list(range(2, 32)) if all_cols else [j for j, n in enumerate(h) if n.endswith("_mean")]
    X = np.array([[float(r[j]) for j in cols] for r in rows])
    y = np.array([1 if r[1].strip() == "M" else 0 for r in rows])
    assert X.shape == (569, len(cols))
    return X, y, [h[j] for j in cols]


def tumours(all_cols=False, scale=True):
    """The training tumours (400) and the test tumours (169) of classify.Tumours: Xtr, ytr, Xte, yte, names. With
    scale the columns are standardized by the training tumours."""
    X, y, names = wdbc(all_cols)
    idx = shuffle(TUMOUR_SEED, 569)
    te, tr = idx[:169], idx[169:]
    Xtr, Xte = X[tr], X[te]
    if scale:
        m, s = Xtr.mean(0), Xtr.std(0, ddof=1)
        Xtr, Xte = (Xtr - m) / s, (Xte - m) / s
    return Xtr, y[tr], Xte, y[te], names


def penguins_std():
    """The 342 penguins with the four measurements standardized, and the species 0, 1, 2."""
    X, y = penguins()
    return (X - X.mean(0)) / X.std(0, ddof=1), y


def digits():
    """The 1200 training and the 597 test digits of classify.Digits, the pixel counts divided by 16."""
    _, rows = read("digits8x8.csv")
    X = np.array([[float(v) for v in r[:64]] for r in rows]) / 16
    y = np.array([int(r[64].strip()[0]) for r in rows])
    idx = shuffle(DIGIT_SEED, len(y))
    te, tr = idx[:597], idx[597:]
    return X[tr], y[tr], X[te], y[te]


def gaussians(seed, means, chols, sizes):
    """sizes[k] points m_k + L_k z for each class k in turn, z standard normal (classify.Gaussians)."""
    r, X, y = Rng(seed), [], []
    for k, m in enumerate(means):
        for _ in range(sizes[k]):
            z = np.array([r.normal() for _ in m])
            X.append(np.asarray(m, float) + chols[k] @ z)
            y.append(k)
    return np.array(X), np.array(y)


def errors(pred, y):
    return int(np.sum(np.asarray(pred) != np.asarray(y)))


def confusion(pred, y, K):
    """The K by K matrix whose entry (a, b) counts the points of class a called b."""
    C = np.zeros((K, K), dtype=int)
    np.add.at(C, (np.asarray(y), np.asarray(pred)), 1)
    return C


class Gaussian:
    """Gaussian classes fitted by maximum likelihood: LDA with the pooled covariance (divisor n - K) when pooled,
    QDA with the class covariances (divisor n_k - 1) otherwise."""

    def __init__(self, X, y, K, pooled):
        n = len(y)
        self.prior = np.array([np.mean(y == k) for k in range(K)])
        self.mean = np.array([X[y == k].mean(0) for k in range(K)])
        S = [(X[y == k] - self.mean[k]).T @ (X[y == k] - self.mean[k]) for k in range(K)]
        W = sum(S) / (n - K)
        self.cov = [W if pooled else S[k] / (np.sum(y == k) - 1) for k in range(K)]

    def scores(self, X):
        """The scores log pi_k - log det(Sigma_k) / 2 - (x - mu_k)^T Sigma_k^{-1} (x - mu_k) / 2, one column a class."""
        out = []
        for k, C in enumerate(self.cov):
            L = np.linalg.cholesky(C)
            Z = np.linalg.solve(L, (np.atleast_2d(X) - self.mean[k]).T)
            out.append(np.log(self.prior[k]) - np.log(np.diag(L)).sum() - (Z * Z).sum(0) / 2)
        return np.array(out).T

    def predict(self, X):
        return np.argmax(self.scores(X), 1)

    def posterior(self, X):
        s = self.scores(X)
        e = np.exp(s - s.max(1, keepdims=True))
        return e / e.sum(1, keepdims=True)


def fisher(X, y, K):
    """The eigenvalues of W^{-1} B, largest first, and the directions w with w^T W w = n - K, each with its entry of
    largest size positive (classify.Fisher)."""
    n = len(y)
    m = X.mean(0)
    W = sum((X[y == k] - X[y == k].mean(0)).T @ (X[y == k] - X[y == k].mean(0)) for k in range(K))
    B = sum(np.sum(y == k) * np.outer(X[y == k].mean(0) - m, X[y == k].mean(0) - m) for k in range(K))
    L = np.linalg.cholesky(W)
    Li = np.linalg.inv(L)
    vals, V = np.linalg.eigh(Li @ B @ Li.T)
    order = np.argsort(vals)[::-1]
    dirs = []
    for k in order:
        w = Li.T @ V[:, k] * np.sqrt(n - K)
        dirs.append(w if w[np.argmax(np.abs(w))] > 0 else -w)
    return vals[order], np.array(dirs)


def sigmoid(t):
    return 1 / (1 + np.exp(-t))


def design(X):
    return np.hstack([np.ones((len(X), 1)), X])


def loglik(D, y, beta, lam=0.0):
    """The log-likelihood of the logistic model on the design D, minus lam/2 times the squares of beta[1:], and its
    gradient."""
    eta = D @ beta
    l = float(np.sum(y * eta - np.logaddexp(0, eta)) - lam * beta[1:] @ beta[1:] / 2)
    g = D.T @ (y - sigmoid(eta))
    g[1:] -= lam * beta[1:]
    return l, g


def irls(X, y, lam=0.0, tol=1e-10, maxit=50):
    """IRLS from beta = 0 (classify.IRLS): the final beta, and the log-likelihood and the gradient norm at each
    iterate."""
    D = design(X)
    beta = np.zeros(D.shape[1])
    P = lam * np.eye(D.shape[1])
    P[0, 0] = 0
    ls, gs = [], []
    for step in range(maxit + 1):
        l, g = loglik(D, y, beta, lam)
        ls.append(l)
        gs.append(float(np.linalg.norm(g)))
        if gs[-1] < tol or step == maxit:
            break
        eta = D @ beta
        p = sigmoid(eta)
        w = p * (1 - p)
        beta = np.linalg.solve(D.T @ (w[:, None] * D) + P, D.T @ (w * eta + y - p))
    return beta, np.array(ls), np.array(gs)


def ascent(X, y, steps):
    """The log-likelihoods of gradient ascent from 0 with the step 4 / M, M the largest eigenvalue of D^T D."""
    D = design(X)
    t = 4 / np.linalg.eigvalsh(D.T @ D)[-1]
    beta = np.zeros(D.shape[1])
    out = np.empty(steps + 1)
    for s in range(steps + 1):
        eta = D @ beta
        out[s] = np.sum(y * eta - np.logaddexp(0, eta))
        beta = beta + t * (D.T @ (y - sigmoid(eta)))
    return out


def softmax_fit(X, y, K, lam, tol=1e-8, maxit=30):
    """Newton's method for the multinomial logistic model with the penalty lam/2 times the squares of all the
    coefficients, from 0 (classify.FitSoftmax): the K by q coefficients and the log-likelihoods."""
    D = design(X)
    n, q = D.shape
    B = np.zeros((K, q))
    Y = np.eye(K)[y]
    ls = []
    for step in range(maxit + 1):
        S = D @ B.T
        lse = np.logaddexp.reduce(S, axis=1)
        ls.append(float(np.sum(S[np.arange(n), y] - lse) - lam * np.sum(B * B) / 2))
        P = np.exp(S - lse[:, None])
        g = ((Y - P).T @ D - lam * B).ravel()
        if np.linalg.norm(g) < tol or step == maxit:
            break
        H = lam * np.eye(K * q)
        for k in range(K):
            for c in range(K):
                w = P[:, k] * ((k == c) - P[:, c])
                H[k * q:(k + 1) * q, c * q:(c + 1) * q] += D.T @ (w[:, None] * D)
        B = B + np.linalg.solve(H, g).reshape(K, q)
    return B, np.array(ls)


def knn(X, y, K, Q, k):
    """The k-NN class of each row of Q, ties to the class of the nearest point among the tied classes, and the share
    of class 1 among the k neighbours (classify.KNN)."""
    pred, frac = [], []
    for x in np.atleast_2d(Q):
        d = ((X - x) ** 2).sum(1)
        nb = np.argsort(d, kind="stable")[:k]
        votes = np.bincount(y[nb], minlength=K)
        top = votes.max()
        pred.append(next(y[j] for j in nb if votes[y[j]] == top))
        frac.append(votes[1] / k if K == 2 else 0.0)
    return np.array(pred), np.array(frac)


def roc(s, y):
    """The points (FPR, TPR) of the ROC curve, one for each distinct score from the largest down, after (0, 0)."""
    s, y = np.asarray(s), np.asarray(y)
    fpr, tpr = [0.0], [0.0]
    for v in np.unique(s)[::-1]:
        fpr.append(np.sum((s >= v) & (y == 0)) / np.sum(y == 0))
        tpr.append(np.sum((s >= v) & (y == 1)) / np.sum(y == 1))
    return np.array(fpr), np.array(tpr)


def trapezoid(x, y):
    return float(np.sum(np.diff(x) * (y[1:] + y[:-1]) / 2))


def auc_pairs(s, y):
    """The share of the pairs (malignant, benign) in which the malignant score is larger, ties counting 1/2."""
    s, y = np.asarray(s), np.asarray(y)
    a, b = s[y == 1][:, None], s[y == 0][None, :]
    return float(np.mean((a > b) + 0.5 * (a == b)))
