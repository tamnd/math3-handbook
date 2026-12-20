"""C5, helpers of the figure programs of Chapter 7. They read the CSV files of examples/C5/data, as the Go package
examples/C5/cluster does, and compute what that package computes: Lloyd's algorithm, random and k-means++ seeding,
agglomerative clustering with the Lance-Williams update, the minimum spanning tree, the silhouette, the adjusted
Rand index and the gap statistic.

Simulated data come from the generator SplitMix64 of Steele, Lea and Flood, which the Go package implements bit for
bit, so that the programs in both languages draw the same points and the same seeds. A normal number comes from
Marsaglia's polar method, which keeps the first of its two numbers."""

import csv
import itertools
import math
import os

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "..", "..", "examples", "C5", "data")

PENGUIN_SPECIES = ["Adelie", "Chinstrap", "Gentoo"]
IRIS_SPECIES = ["setosa", "versicolor", "virginica"]
MASK = (1 << 64) - 1


def read(name):
    """The header and the rows of a data file."""
    with open(os.path.join(DATA, name), newline="") as f:
        rows = list(csv.reader(f))
    return rows[0], rows[1:]


def penguins():
    """The 342 by 4 matrix of the penguins with all four body measurements and their species as 0, 1, 2."""
    _, rows = read("penguins.csv")
    assert len(rows) == 344
    keep = [r for r in rows if all(v != "NA" for v in r[2:6])]
    X = np.array([[float(v) for v in r[2:6]] for r in keep])
    assert X.shape == (342, 4)
    return X, np.array([PENGUIN_SPECIES.index(r[0]) for r in keep])


def iris():
    """The 150 by 4 iris matrix in cm and the species as 0, 1, 2."""
    _, rows = read("iris.csv")
    X = np.array([[float(v) for v in r[:4]] for r in rows])
    assert X.shape == (150, 4)
    return X, np.array([IRIS_SPECIES.index(r[4]) for r in rows])


def standardize(X):
    """The standardized data of Chapter 1: centred columns divided by their sample standard deviations."""
    return (X - X.mean(0)) / X.std(0, ddof=1)


class Rng:
    """SplitMix64, the same stream as cluster.Rng in Go."""

    def __init__(self, seed):
        self.s = seed & MASK

    def next(self):
        self.s = (self.s + 0x9E3779B97F4A7C15) & MASK
        z = self.s
        z = ((z ^ (z >> 30)) * 0xBF58476D1CE4E5B9) & MASK
        z = ((z ^ (z >> 27)) * 0x94D049BB133111EB) & MASK
        return z ^ (z >> 31)

    def float(self):
        """A uniform number in [0, 1) with 53 random bits."""
        return (self.next() >> 11) * 2.0 ** -53

    def intn(self, n):
        return int(self.float() * n)

    def normal(self):
        while True:
            u, v = 2 * self.float() - 1, 2 * self.float() - 1
            s = u * u + v * v
            if 0 < s < 1:
                return u * math.sqrt(-2 * math.log(s) / s)


def blobs(rng, centres, sizes, sd):
    """Points around each centre with independent normal coordinates of standard deviation sd, and their group."""
    X, g = [], []
    for j, (c, m) in enumerate(zip(centres, sizes)):
        for _ in range(m):
            X.append([c[0] + sd * rng.normal(), c[1] + sd * rng.normal()])
            g.append(j)
    return np.array(X), np.array(g)


def disc_groups(rng, centres, m, r):
    """m points uniform in the disc of radius r around each centre, by rejection, and their group."""
    X, g = [], []
    for j, c in enumerate(centres):
        for _ in range(m):
            while True:
                u, v = 2 * rng.float() - 1, 2 * rng.float() - 1
                if u * u + v * v < 1:
                    break
            X.append([c[0] + r * u, c[1] + r * v])
            g.append(j)
    return np.array(X), np.array(g)


def rings(rng, m, radii, sd):
    """m points on each circle of the given radii, at uniform angles, with normal noise of sd in the radius."""
    X, g = [], []
    for j, rad in enumerate(radii):
        for _ in range(m):
            t = 2 * math.pi * rng.float()
            rr = rad + sd * rng.normal()
            X.append([rr * math.cos(t), rr * math.sin(t)])
            g.append(j)
    return np.array(X), np.array(g)


# ------------------------------------------------------------------------------------------------ k-means


def sqdist(X, M):
    """The n by k matrix of squared distances, summed coordinate by coordinate as the Go loops do."""
    D = np.zeros((len(X), len(M)))
    for l in range(X.shape[1]):
        D += (X[:, l:l + 1] - M[:, l][None, :]) ** 2
    return D


def assign(X, M, old=None):
    """The nearest centre of each point, the smallest index on a tie; a point keeps its old centre on a tie."""
    D = sqdist(X, M)
    lab = D.argmin(1)
    if old is not None:
        keep = D[np.arange(len(X)), old] <= D[np.arange(len(X)), lab]
        lab = np.where(keep, old, lab)
    return lab, D


def means(X, lab, M):
    """The mean of each cluster; an empty cluster keeps its centre."""
    M = M.copy()
    for j in range(len(M)):
        if (lab == j).any():
            M[j] = X[lab == j].mean(0)
    return M


def wcss(X, lab, M=None):
    """The within-cluster sum of squares of a partition, about the centres M (the means by default)."""
    k = int(lab.max()) + 1 if M is None else len(M)
    if M is None:
        M = np.array([X[lab == j].mean(0) if (lab == j).any() else X[0] for j in range(k)])
    return float(((X - M[lab]) ** 2).sum())


def lloyd(X, M, iters=1000):
    """Lloyd's algorithm from the centres M: the labels, the centres, the objective after each update, the steps."""
    M = np.array(M, dtype=float)
    lab, _ = assign(X, M)
    trace = []
    for t in range(iters):
        M = means(X, lab, M)
        trace.append(wcss(X, lab, M))
        new, _ = assign(X, M, lab)
        if (new == lab).all():
            return lab, M, trace, t + 1
        lab = new
    return lab, M, trace, iters


def seed_random(rng, X, k):
    """k distinct points chosen uniformly."""
    idx = []
    while len(idx) < k:
        i = rng.intn(len(X))
        if i not in idx:
            idx.append(i)
    return X[idx].copy()


def seed_plusplus(rng, X, k):
    """k-means++: the first centre uniform, each next one with probability proportional to D(x)^2."""
    idx = [rng.intn(len(X))]
    d2 = sqdist(X, X[idx[-1]][None, :])[:, 0]
    while len(idx) < k:
        cum = np.cumsum(d2)
        u = rng.float() * cum[-1]
        i = int(np.searchsorted(cum, u, side="right"))
        i = min(i, len(X) - 1)
        idx.append(i)
        d2 = np.minimum(d2, sqdist(X, X[i][None, :])[:, 0])
    return X[idx].copy()


def kmeans(rng, X, k, runs=10, plusplus=True):
    """The best of `runs` runs of Lloyd's algorithm: labels, centres, objective."""
    best = None
    for _ in range(runs):
        M0 = seed_plusplus(rng, X, k) if plusplus else seed_random(rng, X, k)
        lab, M, trace, _ = lloyd(X, M0)
        if best is None or trace[-1] < best[2]:
            best = (lab, M, trace[-1])
    return best


# ------------------------------------------------------------------------------------------------ hierarchical


def agglomerative(X, linkage):
    """Agglomerative clustering with the Lance-Williams update. The dissimilarity of two points is the Euclidean
    distance, or half the squared distance for Ward linkage, so that a Ward height is the increase of the within-
    cluster sum of squares. Returns the merges (i, j, height, size), where cluster n + t is made by merge t."""
    n = len(X)
    E = np.sqrt(sqdist(X, X))
    d = E * E / 2 if linkage == "ward" else E.copy()
    size = np.ones(n)
    ident = list(range(n))
    active = np.ones(n, bool)
    merges = []
    for t in range(n - 1):
        best, bi, bj = math.inf, -1, -1
        for i in range(n):
            if not active[i]:
                continue
            row = np.where(active[i + 1:], d[i, i + 1:], math.inf)
            if len(row) and row.min() < best:
                best, bi, bj = row.min(), i, i + 1 + int(row.argmin())
        a, b = size[bi], size[bj]
        for c in range(n):
            if not active[c] or c in (bi, bj):
                continue
            dac, dbc, dab = d[bi, c], d[bj, c], best
            if linkage == "single":
                v = 0.5 * dac + 0.5 * dbc - 0.5 * abs(dac - dbc)
            elif linkage == "complete":
                v = 0.5 * dac + 0.5 * dbc + 0.5 * abs(dac - dbc)
            elif linkage == "average":
                v = (a * dac + b * dbc) / (a + b)
            else:
                s = a + b + size[c]
                v = ((a + size[c]) * dac + (b + size[c]) * dbc - size[c] * dab) / s
            d[bi, c] = d[c, bi] = v
        merges.append((ident[bi], ident[bj], float(best), int(a + b)))
        size[bi] = a + b
        ident[bi] = n + t
        active[bj] = False
    return merges


def cut(merges, n, k):
    """The partition into k clusters after the first n - k merges, numbered by their first point."""
    parent = list(range(2 * n - 1))

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    for t, (i, j, _, _) in enumerate(merges[: n - k]):
        parent[find(i)] = n + t
        parent[find(j)] = n + t
    roots = [find(i) for i in range(n)]
    order = {}
    for r in roots:
        order.setdefault(r, len(order))
    return np.array([order[r] for r in roots])


def mst(X):
    """The edges (i, j, length) of a minimum spanning tree of the complete graph by Euclidean distance, by Prim's
    algorithm, in the order Prim adds them."""
    n = len(X)
    E = np.sqrt(sqdist(X, X))
    inside = np.zeros(n, bool)
    inside[0] = True
    best = E[0].copy()
    near = np.zeros(n, int)
    edges = []
    for _ in range(n - 1):
        cand = np.where(inside, math.inf, best)
        j = int(cand.argmin())
        edges.append((int(near[j]), j, float(best[j])))
        inside[j] = True
        upd = E[j] < best
        best = np.where(upd, E[j], best)
        near = np.where(upd, j, near)
    return edges


def mst_cut(X, k):
    """The components of the minimum spanning tree after its k - 1 longest edges are removed."""
    n = len(X)
    edges = sorted(mst(X), key=lambda e: e[2])[: n - k]
    parent = list(range(n))

    def find(x):
        while parent[x] != x:
            x = parent[x]
        return x

    for i, j, _ in edges:
        parent[find(i)] = find(j)
    roots = [find(i) for i in range(n)]
    order = {}
    for r in roots:
        order.setdefault(r, len(order))
    return np.array([order[r] for r in roots])


# ------------------------------------------------------------------------------------------------ validity


def silhouette(X, lab):
    """The silhouette s(i) of each point; a point alone in its cluster has s(i) = 0."""
    E = np.sqrt(sqdist(X, X))
    k = int(lab.max()) + 1
    s = np.zeros(len(X))
    for i in range(len(X)):
        own = lab == lab[i]
        if own.sum() == 1:
            continue
        a = E[i, own].sum() / (own.sum() - 1)
        b = min(E[i, lab == j].mean() for j in range(k) if j != lab[i] and (lab == j).any())
        s[i] = (b - a) / max(a, b)
    return s


def ari(u, v):
    """The adjusted Rand index of two partitions given as labels."""
    n = len(u)
    _, ui = np.unique(u, return_inverse=True)
    _, vi = np.unique(v, return_inverse=True)
    T = np.zeros((ui.max() + 1, vi.max() + 1))
    for a, b in zip(ui, vi):
        T[a, b] += 1

    def c2(x):
        return float((x * (x - 1) / 2).sum())

    idx, a, b = c2(T), c2(T.sum(1)), c2(T.sum(0))
    exp = a * b / (n * (n - 1) / 2)
    return (idx - exp) / ((a + b) / 2 - exp)


def misplaced(lab, truth):
    """The least number of points whose cluster is not the cluster of their class, over the matchings of the
    clusters to the classes."""
    k = int(max(lab.max(), truth.max())) + 1
    best = len(lab)
    for p in itertools.permutations(range(k)):
        best = min(best, int((np.array(p)[lab] != truth).sum()))
    return best


def gap(rng, X, kmax, B=20, runs=5):
    """The gap statistic of Tibshirani, Walther and Hastie with B reference sets uniform in the bounding box of X:
    log W_k, Gap(k) and s_k for k = 1, ..., kmax, with W_k the least within-cluster sum of squares found."""
    lo, hi = X.min(0), X.max(0)
    logw = np.array([math.log(kmeans(rng, X, k, runs)[2]) for k in range(1, kmax + 1)])
    ref = np.zeros((B, kmax))
    for b in range(B):
        R = np.array([[lo[l] + (hi[l] - lo[l]) * rng.float() for l in range(X.shape[1])] for _ in range(len(X))])
        for k in range(1, kmax + 1):
            ref[b, k - 1] = math.log(kmeans(rng, R, k, runs)[2])
    g = ref.mean(0) - logw
    s = ref.std(0) * math.sqrt(1 + 1 / B)
    return logw, g, s


# ------------------------------------------------------------------------------------------------ data sets of the text


def known_optimum():
    """The data with known optimum of Section 7.4: nine groups of 10, 15, ..., 50 points, uniform in discs of radius
    1 around the centres (20i, 20j), i, j = 0, 1, 2, seed 20261221. Any partition that splits or mixes the groups
    costs more than the partition into the groups, so that partition is the optimum for k = 9."""
    rng = Rng(20261221)
    cent = [(20 * i, 20 * j) for j in range(3) for i in range(3)]
    X, g = [], []
    for j, (c, m) in enumerate(zip(cent, range(10, 55, 5))):
        P, _ = disc_groups(rng, [c], m, 1.0)
        X.append(P)
        g += [j] * m
    return np.vstack(X), np.array(g)


def strips(seed=20261232):
    """Two long strips of 50 points each, x uniform in [0, 8] at heights 0 and 1.5, and a round group of 25 points
    around (10.5, 0.75)."""
    rng = Rng(seed)
    X, g = [], []
    for j, y in enumerate([0.0, 1.5]):
        for _ in range(50):
            X.append([8 * rng.float(), y + 0.15 * rng.normal()])
            g.append(j)
    for _ in range(25):
        X.append([10.5 + 0.4 * rng.normal(), 0.75 + 0.4 * rng.normal()])
        g.append(2)
    return np.array(X), np.array(g)


def contingency(lab, truth):
    """The table of counts: rows the clusters, columns the classes."""
    T = np.zeros((int(lab.max()) + 1, int(truth.max()) + 1), int)
    for a, b in zip(lab, truth):
        T[a, b] += 1
    return T


def matching(lab, truth):
    """The class matched to each cluster by the matching with the fewest misplaced points."""
    k = int(max(lab.max(), truth.max())) + 1
    best = min(itertools.permutations(range(k)), key=lambda p: int((np.array(p)[lab] != truth).sum()))
    return np.array(best)


def half_plane_clip(poly, a, b):
    """The part of a convex polygon where a . x <= b."""
    out = []
    for p, q in zip(poly, poly[1:] + poly[:1]):
        fp, fq = a @ p - b, a @ q - b
        if fp <= 0:
            out.append(p)
        if fp * fq < 0:
            out.append(p + (q - p) * fp / (fp - fq))
    return out


def voronoi_cell(C, j, box):
    """The Voronoi cell of centre j inside the box (x0, x1, y0, y1), as a list of corners."""
    x0, x1, y0, y1 = box
    poly = [np.array(v, float) for v in ((x0, y0), (x1, y0), (x1, y1), (x0, y1))]
    for l in range(len(C)):
        if l != j:
            # |x - c_j|^2 <= |x - c_l|^2 is 2 (c_l - c_j) . x <= |c_l|^2 - |c_j|^2.
            poly = half_plane_clip(poly, 2 * (C[l] - C[j]), C[l] @ C[l] - C[j] @ C[j])
    return poly


def dendrogram(merges, n):
    """The leaf order of a dendrogram and the position (x, height) of each node 0, ..., 2n - 2."""
    kids = {n + t: (i, j) for t, (i, j, _, _) in enumerate(merges)}
    order, stack = [], [2 * n - 2]
    while stack:
        v = stack.pop()
        if v < n:
            order.append(v)
        else:
            stack.extend(reversed(kids[v]))
    pos = {v: (float(x), 0.0) for x, v in enumerate(order)}
    for t, (i, j, h, _) in enumerate(merges):
        pos[n + t] = ((pos[i][0] + pos[j][0]) / 2, h)
    return order, pos


# ------------------------------------------------------------------------------------------------ marks


def mark(c, p, k, s=0.05, r=1.0, sy=None):
    """The mark of class k: a filled dot, a hollow dot or a cross, in series1, series2, series3. The cross has
    half width s and half height sy (s by default) in the units of the data."""
    sy = s if sy is None else sy
    if k == 0:
        c.point(tuple(p), color="series1", r=r)
    elif k == 1:
        c.point(tuple(p), color="series2", hollow=True, r=1.2 * r)
    else:
        x, y = p
        c.segment((x - s, y - sy), (x + s, y + sy), color="series3", width=0.5)
        c.segment((x - s, y + sy), (x + s, y - sy), color="series3", width=0.5)
