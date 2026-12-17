"""Shared computations for the figures of N10, Chapter 8 (no figure here): the subshifts of finite type of the
chapter and their counts, the cylinders of the sequence space as intervals of the Cantor set, and the intervals of
the logistic map beyond 4 with a given itinerary.

The counts follow alg:symb-count and the intervals alg:symb-itinerary of the Go package examples/N10/shift, in
exact integers and in floating point.
"""

import itertools
import math

# A[i][j] = 1 when the symbol j may follow the symbol i.
FULL2 = [[1, 1], [1, 1]]
GOLDEN = [[1, 1], [1, 0]]
THREE = [[1, 1, 0], [0, 0, 1], [1, 0, 0]]
PHI = (1 + math.sqrt(5)) / 2


def mul(a, b):
    n = len(a)
    return [[sum(a[i][k] * b[k][j] for k in range(n)) for j in range(n)] for i in range(n)]


def power(a, n):
    r = [[int(i == j) for j in range(len(a))] for i in range(len(a))]
    for _ in range(n):
        r = mul(r, a)
    return r


def words(a, n):
    """The number of allowed words of length n >= 1, the sum of the entries of A^(n-1)."""
    return sum(map(sum, power(a, n - 1)))


def trace(a, n):
    """The trace of A^n, the number of points with sigma^n(s) = s."""
    p = power(a, n)
    return sum(p[i][i] for i in range(len(a)))


def search(a, n):
    """The allowed words of length n and the periodic ones among them, by listing all N^n words."""
    w = p = 0
    for s in itertools.product(range(len(a)), repeat=n):
        if all(a[s[i]][s[i + 1]] for i in range(n - 1)):
            w += 1
            p += a[s[-1]][s[0]]
    return w, p


def perron(a, steps=200):
    """The Perron root of a primitive matrix, by the power method."""
    v = [1.0] * len(a)
    lam = 0.0
    for _ in range(steps):
        u = [sum(a[i][j] * v[j] for j in range(len(a))) for i in range(len(a))]
        lam = max(u)
        v = [x / lam for x in u]
    return lam


def cantor_interval(w):
    """The interval of the Cantor set C of the sequences that begin with the word w, under h(s) = sum 2 s_k 3^-(k+1)."""
    lo = sum(2 * s * 3.0 ** -(k + 1) for k, s in enumerate(w))
    return lo, lo + 3.0 ** -len(w)


def all_words(n):
    return [tuple(w) for w in itertools.product((0, 1), repeat=n)]


def wstr(w):
    return "".join(map(str, w))


def logistic(mu):
    return lambda x: mu * x * (1 - x)


def logistic_interval(mu, w):
    """The interval of the points of [0, 1] whose itinerary under f(x) = mu x (1 - x) begins with w, mu > 4."""
    def branch(s, y):
        r = math.sqrt(1 - 4 * y / mu)
        return (1 - r) / 2 if s == 0 else (1 + r) / 2
    lo, hi = 0.0, 1.0
    for s in reversed(w):
        lo, hi = sorted((branch(s, lo), branch(s, hi)))
    return lo, hi


def itinerary(mu, x, n):
    f = logistic(mu)
    out = []
    for _ in range(n):
        assert 0 <= x <= 1
        out.append(0 if x < 0.5 else 1)
        x = f(x)
    return tuple(out)


def _trim(pts, p, q, r):
    """The points of a curve from p to q outside the discs of radius r around them."""
    return [z for z in pts if math.dist(z, p) >= r and math.dist(z, q) >= r]


def draw_digraph(c, pos, edges, r=0.22, color="ink", width=0.8, labels=None):
    """The graph with the vertices pos[i] and the edges (i, j, bend); an edge (i, i, angle) is a loop at i in the
    direction angle (degrees). Each vertex is a circle of radius r with its name inside."""
    from mhb.figlib import style
    for i, p in enumerate(pos):
        c.circle(p, r, color="ink", width=style.AXIS)
        c.label(p, (labels or [str(k) for k in range(len(pos))])[i], pos="center", size="footnotesize")
    for i, j, bend in edges:
        p = pos[i]
        if i == j:
            a = math.radians(bend)

            def at(deg, rho):
                return (p[0] + rho * math.cos(a + math.radians(deg)), p[1] + rho * math.sin(a + math.radians(deg)))
            q0, q1, q2, q3 = at(28, r), at(38, 3.0 * r), at(-38, 3.0 * r), at(-28, r)
            pts = [tuple((1 - t) ** 3 * u + 3 * t * (1 - t) ** 2 * v + 3 * t * t * (1 - t) * w + t ** 3 * z
                         for u, v, w, z in zip(q0, q1, q2, q3)) for t in (s / 60 for s in range(61))]
            c.path(pts, color=color, width=width, arrow="->")
            continue
        q = pos[j]
        m = ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)
        n = (-(q[1] - p[1]), q[0] - p[0])
        k = (m[0] + bend * n[0], m[1] + bend * n[1])
        pts = [((1 - t) ** 2 * p[0] + 2 * t * (1 - t) * k[0] + t * t * q[0],
                (1 - t) ** 2 * p[1] + 2 * t * (1 - t) * k[1] + t * t * q[1]) for t in (s / 80 for s in range(81))]
        c.path(_trim(pts, p, q, r * 1.05), color=color, width=width, arrow="->")
