"""Helpers for the figures of C5, Chapter 9 (spectral clustering). They follow the Go package
examples/C5/spectral step by step, so that each figure checks the numbers of the text: the same SplitMix64 stream
(Rng of _kmc), the same sums of squares coordinate by coordinate, the same order of ties in the nearest-neighbour
lists, and the same k-means with k-means++ seeding."""

import math

import numpy as np

from _kmc import Rng, ari, blobs, contingency, kmeans, read, rings  # noqa: F401 (used by the figure programs)

# ------------------------------------------------------------------------------------------------ data


def moons(rng, m, sd):
    """m points on each of two half circles, (cos t, sin t) and (1 - cos t, 1/2 - sin t) for uniform t in [0, pi),
    with normal noise of sd in both coordinates, as spectral.Moons."""
    X, g = [], []
    for j in range(2):
        for _ in range(m):
            t = math.pi * rng.float()
            x, y = math.cos(t), math.sin(t)
            if j == 1:
                x, y = 1 - x, 0.5 - y
            X.append([x + sd * rng.normal(), y + sd * rng.normal()])
            g.append(j)
    return np.array(X), np.array(g)


def three_blobs():
    """The three simulated groups of Sections 9.3 and 9.6: 50 points around each of (0, 0), (4, 0), (2, 3.4) with
    standard deviation 0.7, seed 20261902."""
    return blobs(Rng(20261902), [(0, 0), (4, 0), (2, 3.4)], [50, 50, 50], 0.7)


def karate():
    """The edges (0-based) of the karate club and a boolean vector: True for the club of the instructor."""
    _, rows = read("karate-edges.csv")
    E = [(int(a) - 1, int(b) - 1) for a, b in rows]
    _, mem = read("karate-members.csv")
    hi = np.array([r[1] == "Mr. Hi" for r in mem])
    assert len(E) == 78 and len(hi) == 34
    return E, hi


def digits():
    """The 1797 by 64 matrix of the digits and their labels 0, ..., 9."""
    _, rows = read("digits8x8.csv")
    X = np.array([[float(v) for v in r[:64]] for r in rows])
    return X, np.array([int(r[64]) for r in rows])


def cut_example():
    """Two complete graphs on the vertices 0..4 and 5..9, the edges {2, 7} and {3, 8}, and the leaf 10 on 0."""
    E = [(a + s, b + s) for a in range(5) for b in range(a + 1, 5) for s in (0, 5)]
    return from_edges(11, E + [(2, 7), (3, 8), (0, 10)])


def random_graph(rng, n, p):
    """A connected graph on n vertices: each pair is an edge with probability p, of weight uniform on [0.1, 1]."""
    while True:
        W = np.zeros((n, n))
        for i in range(n):
            for j in range(i + 1, n):
                if rng.float() < p:
                    W[i, j] = W[j, i] = 0.1 + 0.9 * rng.float()
        if components(W) == 1:
            return W


# ------------------------------------------------------------------------------------------------ graphs


def from_edges(n, E):
    W = np.zeros((n, n))
    for a, b in E:
        W[a, b] = W[b, a] = 1.0
    return W


def sqd(X):
    """The squared distances, summed coordinate by coordinate as cluster.SqDist does."""
    D = np.zeros((len(X), len(X)))
    for l in range(X.shape[1]):
        D += (X[:, l][:, None] - X[:, l][None, :]) ** 2
    return D


def epsilon(X, eps):
    W = (sqd(X) <= eps * eps).astype(float)
    np.fill_diagonal(W, 0)
    return W


def gaussian(X, sigma):
    W = np.exp(-sqd(X) / (2 * sigma * sigma))
    np.fill_diagonal(W, 0)
    return W


def nearest(X, k):
    """The k nearest other points of each point, nearest first, ties to the smaller index."""
    D = sqd(X)
    out = []
    for i in range(len(X)):
        order = [j for j in np.argsort(D[i], kind="stable") if j != i]
        out.append(order[:k])
    return out


def knn(X, k, mutual=False):
    nb = nearest(X, k)
    W = np.zeros((len(X), len(X)))
    for i in range(len(X)):
        for j in nb[i]:
            if mutual and i not in nb[j]:
                continue
            W[i, j] = W[j, i] = 1.0
    return W


def edges(W, above=0.0):
    return int((np.triu(W, 1) > above).sum())


def components(W):
    n, seen, c = len(W), np.zeros(len(W), bool), 0
    for s in range(n):
        if seen[s]:
            continue
        c += 1
        stack, seen[s] = [s], True
        while stack:
            v = stack.pop()
            for u in np.nonzero(W[v])[0]:
                if not seen[u]:
                    seen[u] = True
                    stack.append(u)
    return c


# ------------------------------------------------------------------------------------------------ Laplacians


def laplacian(W):
    return np.diag(W.sum(1)) - W


def lsym(W):
    s = 1 / np.sqrt(W.sum(1))
    return np.eye(len(W)) - s[:, None] * W * s[None, :]


def smallest(A):
    """The eigenvalues in increasing order and the eigenvectors as columns."""
    return np.linalg.eigh(A)


# ------------------------------------------------------------------------------------------------ cuts


def vol(W, S):
    return float(W.sum(1)[S].sum())


def cut(W, S):
    return float(W[np.ix_(S, ~S)].sum())


def conductance(W, S):
    return cut(W, S) / min(vol(W, S), vol(W, ~S))


def ratio_cut(W, S):
    return cut(W, S) / S.sum() + cut(W, S) / (~S).sum()


def ncut(W, S):
    return cut(W, S) / vol(W, S) + cut(W, S) / vol(W, ~S)


def min_conductance(W):
    """phi(G) by trying all sets that leave out the last vertex."""
    n, best = len(W), math.inf
    for mask in range(1, 1 << (n - 1)):
        S = np.array([(mask >> i) & 1 == 1 for i in range(n)])
        best = min(best, conductance(W, S))
    return best


def sweep(W, f):
    """The order of the vertices by f_i / sqrt(d_i), and the conductances of the first j + 1 of them."""
    d = W.sum(1)
    order = np.argsort(f / np.sqrt(d), kind="stable")
    total, inside = d.sum(), np.zeros(len(W), bool)
    c, v, phi = 0.0, 0.0, []
    for x in order[:-1]:
        c += d[x] - 2 * W[x, inside].sum()
        v += d[x]
        inside[x] = True
        phi.append(c / min(v, total - v))
    return order, np.array(phi)


# ------------------------------------------------------------------------------------------------ clustering


def embed(U, k):
    T = U[:, :k].copy()
    r = np.linalg.norm(T, axis=1)
    T[r > 0] /= r[r > 0][:, None]
    return T


def njw(rng, W, k, runs, U=None):
    """Spectral clustering of Ng, Jordan and Weiss: labels and the embedded points."""
    if U is None:
        U = smallest(lsym(W))[1]
    T = embed(U, k)
    return kmeans(rng, T, k, runs)[0], T


def misplaced(lab, truth):
    """The least number of points off their class over the matchings of clusters to classes, by dynamic
    programming over the sets of classes used, as spectral.Misplaced."""
    C = contingency(lab, truth)
    kc, kt = C.shape
    best = {0: 0}
    for c in range(kc):
        nxt = {}
        for used, v in best.items():
            nxt[used] = max(nxt.get(used, -1), v)
            for t in range(kt):
                if not used >> t & 1:
                    u = used | 1 << t
                    nxt[u] = max(nxt.get(u, -1), v + int(C[c, t]))
        best = nxt
    return len(lab) - max(best.values())


# ------------------------------------------------------------------------------------------------ drawing


def layout(W, iters=300):
    """A drawing of a graph by stress majorization of its shortest-path distances, started from classical
    scaling, then turned so that vertex 0 lies left of vertex n - 1 on a horizontal line."""
    n = len(W)
    D = np.full((n, n), np.inf)
    for s in range(n):
        D[s, s], front = 0, [s]
        while front:
            nxt = []
            for v in front:
                for u in np.nonzero(W[v])[0]:
                    if D[s, u] == np.inf:
                        D[s, u] = D[s, v] + 1
                        nxt.append(u)
            front = nxt
    J = np.eye(n) - 1 / n
    ev, V = np.linalg.eigh(-0.5 * J @ (D ** 2) @ J)
    X = V[:, -2:] * np.sqrt(ev[-2:])
    w = np.zeros((n, n))
    off = ~np.eye(n, dtype=bool)
    w[off] = D[off] ** -2.0
    Lw = np.diag(w.sum(1)) - w
    P = np.linalg.pinv(Lw)
    for _ in range(iters):
        dist = np.sqrt(sqd(X))
        B = np.zeros((n, n))
        B[off] = -w[off] * D[off] / np.maximum(dist[off], 1e-12)
        np.fill_diagonal(B, -B.sum(1))
        X = P @ B @ X
    v = X[n - 1] - X[0]
    a = -math.atan2(v[1], v[0])
    R = np.array([[math.cos(a), -math.sin(a)], [math.sin(a), math.cos(a)]])
    X = (X - X.mean(0)) @ R.T
    if (X[:, 1] ** 3).sum() < 0:                   # a fixed mirror image: the longer arms point up
        X[:, 1] = -X[:, 1]
    return X / np.abs(X).max()


def square(c, p, h, color, hy=None):
    """A filled square of half width h (and half height hy, h by default, for panels that are not to scale) at p,
    in the layer of the dots, so that a ring drawn before it stays under it."""
    from mhb.figlib import MARK
    x, y = p
    hy = h if hy is None else hy
    c.polygon([(x - h, y - hy), (x + h, y - hy), (x + h, y + hy), (x - h, y + hy)], color=color, fill=color,
              width=0.5, layer=MARK)
