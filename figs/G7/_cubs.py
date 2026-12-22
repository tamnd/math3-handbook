"""Drawing of real cubic surfaces for G7, Chapter 11: a shaded surface in a ball, with exact hidden lines.

A surface is a form F of degree 3 in four variables and a matrix M whose columns are the images of the three directions
of space and of the centre of the ball: the point X stands for the vector M (X, 1). The unit ball is drawn.
The file also computes the 27 complex lines from one of them, with the five planes of thm:cubs-five-planes.
"""

import itertools

import numpy as np

from mhb.figlib import tint


def tensor(F):
    """The symmetric tensor T with F(v) = T(v, v, v)."""
    E, T = np.eye(4), np.zeros((4, 4, 4))
    for i, j, k in itertools.product(range(4), repeat=3):
        a, b, c = E[i], E[j], E[k]
        T[i, j, k] = (F(a + b + c) - F(a + b) - F(b + c) - F(a + c) + F(a) + F(b) + F(c)) / 6
    return T


class Surface:
    def __init__(self, F, M):
        self.M = np.asarray(M, float)
        self.T = np.einsum("ijk,ia,jb,kc", tensor(F), self.M, self.M, self.M)
        self.T /= np.abs(self.T).max()

    def ray(self, X, e):
        """The coefficients of F(X + t e), from the constant one on."""
        V, d = np.concatenate([X, np.ones(X.shape[:-1] + (1,))], -1), np.append(e, 0.0)
        A = np.einsum("ijk,...k->...ij", self.T, V)
        B = self.T @ d
        c0 = np.einsum("...ij,...i,...j", A, V, V)
        c1 = 3 * np.einsum("...ij,...i,j", A, V, d)
        c2 = 3 * np.einsum("ij,...i,j", B, V, d)
        return c0, c1, c2, np.broadcast_to(d @ B @ d, c0.shape)

    def normal(self, X):
        V = np.concatenate([X, np.ones(X.shape[:-1] + (1,))], -1)
        g = np.einsum("ijk,...j,...k->...i", self.T, V, V)[..., :3]
        return g / np.maximum(np.linalg.norm(g, axis=-1, keepdims=True), 1e-12)

    def first(self, X, e, t0, t1, steps=160):
        """The largest t in [t0, t1] with F(X + t e) = 0, or nan."""
        c = self.ray(X, e)
        f = lambda t: c[0] + t * (c[1] + t * (c[2] + t * c[3]))
        hi, fh = t1.copy(), f(t1)
        lo, out = hi.copy(), np.full(hi.shape, np.nan)
        open_ = np.isfinite(t1)
        a, b = np.full(hi.shape, np.nan), np.full(hi.shape, np.nan)
        for s in range(1, steps + 1):
            t = t1 + (t0 - t1) * s / steps
            ft = f(t)
            new = open_ & (fh * ft <= 0)
            a[new], b[new] = t[new], hi[new]
            open_ &= ~new
            hi, fh = t, ft
        for _ in range(40):
            m = (a + b) / 2
            same = f(m) * f(b) > 0
            b, a = np.where(same, m, b), np.where(same, a, m)
        out = (a + b) / 2
        return out

    def seen(self, X, e, eps=0.012):
        """Is the point X of the surface in front of all other points of the surface in the ball?"""
        c0, c1, c2, c3 = self.ray(X, e)
        p, r = X @ e, (X * X).sum(-1)
        t1 = -p + np.sqrt(np.maximum(p * p - r + 1.0, 0))
        ok = np.ones(p.shape, bool)
        for n in np.ndindex(p.shape):
            for t in np.roots([c3[n], c2[n], c1[n]]):
                if abs(t.imag) < 1e-9 and eps < t.real < t1[n]:
                    ok[n] = False
        return ok


def loops(f, level, exact):
    """The curves f = level on the unit grid, closed, with the larger values on the left. The function exact gives the
    values between the grid points, and the crossings with the edges of the grid come from a bisection with it."""
    ny, nx = f.shape
    nxt, pos = {}, {}

    def cut(p, q):
        k = (p, q) if p < q else (q, p)
        pos[k] = None
        return k

    up = f >= level
    mixed = np.argwhere(~((up[:-1, :-1] == up[1:, :-1]) & (up[:-1, :-1] == up[:-1, 1:]) & (up[:-1, :-1] == up[1:, 1:])))
    for y, x in mixed.tolist():
        for tri in (((x, y), (x + 1, y), (x + 1, y + 1)), ((x, y), (x + 1, y + 1), (x, y + 1))):
            u = [bool(up[q[1], q[0]]) for q in tri]
            if sum(u) in (1, 2):
                i = u.index(sum(u) == 1)
                a, b, c = tri[i], tri[(i + 1) % 3], tri[(i + 2) % 3]
                s, t = cut(a, b), cut(a, c)
                if sum(u) == 1:
                    nxt[s] = t
                else:
                    nxt[t] = s
    if not pos:
        return []
    A, B = np.array(list(pos), float).transpose(1, 0, 2)            # the ends of the edges, A below the level
    swap = f[A[:, 1].astype(int), A[:, 0].astype(int)] >= level
    A[swap], B[swap] = B[swap], A[swap]
    shift = 0.01 * level * (B - A)                                  # so the curves of a jump over many levels are nested
    for _ in range(7):
        m = (A + B) / 2
        high = exact(m[:, 0], m[:, 1]) >= level
        A, B = np.where(high[:, None], A, m), np.where(high[:, None], m, B)
    pos, out = dict(zip(pos, (A + B) / 2 + shift)), []
    while nxt:
        k0, k = nxt.popitem()
        P = [pos[k0]]
        while k != k0:
            P.append(pos[k])
            k = nxt.pop(k)
        out.append(np.array(P))
    return out


def thin(P, tol):
    """Douglas and Peucker on an open polyline."""
    keep, todo = {0, len(P) - 1}, [(0, len(P) - 1)]
    while todo:
        i, j = todo.pop()
        if j - i < 2:
            continue
        d, Q = P[j] - P[i], P[i + 1:j] - P[i]
        L = np.hypot(*d)
        h = np.abs(Q[:, 0] * d[1] - Q[:, 1] * d[0]) / L if L > 1e-9 else np.hypot(Q[:, 0], Q[:, 1])
        k = int(h.argmax())
        if h[k] > tol:
            keep.add(i + 1 + k)
            todo += [(i, i + 1 + k), (i + 1 + k, j)]
    return P[sorted(keep)]


def area(P):
    return 0.5 * float(np.sum(P[:, 0] * np.roll(P[:, 1], -1) - P[:, 1] * np.roll(P[:, 0], -1)))


LIGHT = (0.35, 0.55, 0.75)              # right, up, to the eye
BACK, FRONT = 4, 6                      # the numbers of tones of the two sides


def tones(S, cam, x, y):
    """The tones at the points (x, y) of the page: 0 outside, then the side with F < 0, then the other side."""
    e = cam.eye
    X = x[..., None] * cam.right + y[..., None] * cam.up
    r = 1 - (X * X).sum(-1)
    t1 = np.where(r > 0, np.sqrt(np.maximum(r, 0)), np.nan)
    t = S.first(X, e, -t1, t1)
    P = X + np.nan_to_num(t)[..., None] * e
    N = S.normal(P)
    side = N @ e > 0
    N = np.where(side[..., None], N, -N)
    L = np.array(LIGHT) / np.linalg.norm(LIGHT)
    b = np.clip(N @ (L[0] * cam.right + L[1] * cam.up + L[2] * e), 0.001, 0.999)   # not 0: a dark point is no hole
    v = np.where(side, 1 + BACK + FRONT * b, 1 + BACK * b)
    return np.where(np.isfinite(t), v, 0.0)


def surface(cv, S, n=260, at=(0, 0), tol=0.13):
    """Draw the surface. The tones are nested regions, and the larger ones come first."""
    u = np.linspace(-1.02, 1.02, n)
    step, todo = u[1] - u[0], []
    exact = lambda x, y: tones(S, cv.camera, u[0] + step * x, u[0] + step * y)
    v = exact(*np.meshgrid(np.arange(n), np.arange(n)))
    for k in range(1, 1 + BACK + FRONT):
        for P in loops(v, k + 1e-6, exact):
            a = area(P)
            if abs(a) > 3:
                todo.append((abs(a), k if a > 0 else k - 1, P))
    colour = ["white"] + [tint("muted", 0.42 + 0.46 * i / (BACK - 1)) for i in range(BACK)] + \
        [tint("accent", 0.34 + 0.58 * i / (FRONT - 1)) for i in range(FRONT)]
    for _, k, P in sorted(todo, key=lambda w: -w[0]):
        h = len(P) // 2
        Q = np.concatenate([thin(P[:h + 1], tol)[:-1], thin(np.concatenate([P[h:], P[:1]]), tol)[:-1]])
        if len(Q) > 2:
            cv.path([(at[0] + u[0] + step * x, at[1] + u[0] + step * y) for x, y in Q], color=None, closed=True,
                    fill=colour[k])


def chord(S, p, q):
    """The part in the ball of the line through the points p and q of projective space, or None."""
    A = np.linalg.solve(S.M, np.column_stack([p, q]))               # columns (X, h)
    n = A[3] / np.hypot(*A[3])
    d = A @ np.array([-n[1], n[0]])                                 # the point at infinity of the line
    o = A @ n
    o, d = o[:3] / o[3], d[:3] / np.linalg.norm(d[:3])
    o = o - (o @ d) * d
    r = 1 - o @ o
    return None if r <= 0 else (o - r ** 0.5 * d, o + r ** 0.5 * d)


def line(cv, S, ends, color="ink", width=0.9, at=(0, 0), hidden=None, n=240):
    """Draw a line of the surface, only the parts that are seen. The width of the hidden parts is hidden."""
    a, b = ends
    s = np.linspace(0, 1, n)
    X = a + s[:, None] * (b - a)
    ok = S.seen(X, cv.camera.eye)
    for i in range(1, n - 1):                                       # single wrong points at a crossing
        if ok[i - 1] == ok[i + 1]:
            ok[i] = ok[i - 1]
    P, i = np.asarray(cv.camera.project(X)) + np.array(at), 0
    while i < n:
        j = i
        while j + 1 < n and ok[j + 1] == ok[i]:
            j += 1
        if ok[i] and j > i:
            cv.segment(P[max(i - 1, 0)], P[min(j + 1, n - 1)], color=color, width=width)
        elif hidden and j > i:
            cv.segment(P[i], P[j], color=color, width=hidden, dash="dotted")
        i = j + 1


# The 27 lines.

def key(p, q):
    """The Pluecker coordinates of a line, scaled."""
    v = np.array([p[i] * q[j] - p[j] * q[i] for i, j in itertools.combinations(range(4), 2)])
    return v / v[int(np.argmax(np.abs(v) > 0.6 * np.abs(v).max()))]


def meeting(T, p, q):
    """The ten lines that meet the line p q, two for each zero of the form Delta of degree 5."""
    Q = np.linalg.qr(np.column_stack([p, q]) + 0j)[0]
    p, q = Q[:, 0], Q[:, 1]
    V = np.linalg.svd(np.array([p, q]).conj())[2]
    r, s = V[2].conj(), V[3].conj()
    t = lambda *v: np.einsum("ijk,i,j,k", T + 0j, *v)

    def conic(a, b):
        n = a * r + b * s
        return n, 3 * t(p, p, n), 6 * t(p, q, n), 3 * t(q, q, n), 3 * t(p, n, n), 3 * t(q, n, n), t(n, n, n)

    def delta(z):
        _, a, b, c, d, e, f = conic(np.cos(th) - z * np.sin(th), np.sin(th) + z * np.cos(th))
        return 4 * a * c * f + b * d * e - a * e * e - c * d * d - f * b * b

    th, out, x = 0.7345, [], np.linspace(-1, 1, 6)
    for z in np.roots(np.linalg.solve(np.vander(x + 0j), [delta(z) for z in x])):
        a, b = np.cos(th) - z * np.sin(th), np.sin(th) + z * np.cos(th)
        h = np.hypot(abs(a), abs(b))
        n, a, b, c, d, e, f = conic(a / h, b / h)
        m = np.array([[2 * a, b, d], [b, 2 * c, e], [d, e, 2 * f]]) / 2
        B = -np.array([np.cross(m[(i + 1) % 3], m[(i + 2) % 3]) for i in range(3)])
        k = int(np.argmax(np.abs(np.diag(B))))
        v = B[:, k] / np.sqrt(B[k, k] + 0j)
        R = m + np.array([[0, v[2], -v[1]], [-v[2], 0, v[0]], [v[1], -v[0], 0]])     # rank 1: the two factors
        i, j = np.unravel_index(np.argmax(np.abs(R)), (3, 3))
        for g in (R[i, :], R[:, j]):
            K = np.linalg.svd(g.reshape(1, 3))[2][1:].conj()
            out.append(tuple(w[0] * p + w[1] * q + w[2] * n for w in K))
    return out


def real_lines(F, p, q):
    """The real lines of the surface F, which contains the line p q. The program checks that there are 27 lines."""
    T = tensor(F)
    found, i = [(np.array(p) + 0j, np.array(q) + 0j)], 0
    keys = [key(*found[0])]
    while i < len(found) and len(found) < 40:
        for L in meeting(T, *found[i]):
            k = key(*L)
            if all(np.abs(k - u).max() > 1e-5 for u in keys):
                keys.append(k)
                found.append(L)
        i += 1
    assert len(found) == 27
    out = []
    for k in keys:
        if np.abs(k.imag).max() < 1e-6:
            A = np.zeros((4, 4))
            for x, (i, j) in zip(k.real, itertools.combinations(range(4), 2)):
                A[i, j], A[j, i] = x, -x
            U = np.linalg.svd(A)[0]
            for s in np.linspace(-1, 1, 5):
                assert abs(F(U[:, 0] + s * U[:, 1])) < 1e-6
            out.append((U[:, 0], U[:, 1]))
    return out
