"""Shared drawing for the figures of G2, Chapter 4 (no figure here): the seventeen wallpaper groups and the seven
frieze groups from their generators, the copies of a motif under a group, and the mirrors, glide axes and rotation
centres of a group.

A group is a basis u, v of its lattice of translations (v = None for a frieze) and a list of generators (A, b), each
the isometry x -> A x + b. The program closes the generators modulo the translations and keeps one element for each
matrix of the point group, as the Go package examples/G2/wallpaper does. So a figure draws the copies that the group
makes, and a drawing cannot disagree with the group.
"""

import math

import numpy as np

EPS = 1e-7


def rot(deg):
    t = math.radians(deg)
    return np.array([[math.cos(t), -math.sin(t)], [math.sin(t), math.cos(t)]])


def ref(deg):
    """The reflection in the line through 0 at the angle deg."""
    t = math.radians(2 * deg)
    return np.array([[math.cos(t), math.sin(t)], [math.sin(t), -math.cos(t)]])


I2 = np.eye(2)
OBLIQUE = (np.array([1.0, 0.0]), np.array([0.35, 0.85]))
RECT = (np.array([1.0, 0.0]), np.array([0.0, 0.75]))
CENTRED = (np.array([1.0, 0.0]), np.array([0.5, 0.75]))
SQUARE = (np.array([1.0, 0.0]), np.array([0.0, 1.0]))
HEX = (np.array([1.0, 0.0]), np.array([0.5, math.sqrt(3) / 2]))


def _z(x, y=0.0):
    return np.array([x, y])


# name: (lattice, generators, orbifold signature), in the order of the text
WALLPAPER = {
    "p1": (OBLIQUE, [], "o"),
    "p2": (OBLIQUE, [(-I2, _z(0))], "2222"),
    "pm": (RECT, [(ref(90), _z(0))], "**"),
    "pg": (RECT, [(ref(90), _z(0, 0.375))], "xx"),
    "cm": (CENTRED, [(ref(90), _z(0))], "*x"),
    "pmm": (RECT, [(ref(0), _z(0)), (ref(90), _z(0))], "*2222"),
    "pmg": (RECT, [(-I2, _z(0)), (ref(90), _z(0.5))], "22*"),
    "pgg": (RECT, [(-I2, _z(0)), (ref(90), _z(0.5, 0.375))], "22x"),
    "cmm": (CENTRED, [(ref(0), _z(0)), (ref(90), _z(0))], "2*22"),
    "p4": (SQUARE, [(rot(90), _z(0))], "442"),
    "p4m": (SQUARE, [(rot(90), _z(0)), (ref(0), _z(0))], "*442"),
    "p4g": (SQUARE, [(rot(90), _z(0)), (ref(0), _z(0.5, 0.5))], "4*2"),
    "p3": (HEX, [(rot(120), _z(0))], "333"),
    "p3m1": (HEX, [(rot(120), _z(0)), (ref(90), _z(0))], "*333"),
    "p31m": (HEX, [(rot(120), _z(0)), (ref(0), _z(0))], "3*3"),
    "p6": (HEX, [(rot(60), _z(0))], "632"),
    "p6m": (HEX, [(rot(60), _z(0)), (ref(0), _z(0))], "*632"),
}

# name: (generators, international name, orbifold signature); the translations are Z (1, 0)
FRIEZE = {
    "hop": ([], "p1", r"\infty\infty"),
    "step": ([(ref(0), _z(0.5))], "p11g", r"\infty\times"),
    "sidle": ([(ref(90), _z(0))], "p1m1", r"{*}\infty\infty"),
    "spinning hop": ([(-I2, _z(0))], "p2", r"22\infty"),
    "spinning sidle": ([(-I2, _z(0)), (ref(90), _z(0.5))], "p2mg", r"2{*}\infty"),
    "jump": ([(ref(0), _z(0))], "p11m", r"\infty{*}"),
    "spinning jump": ([(-I2, _z(0)), (ref(0), _z(0))], "p2mm", r"{*}22\infty"),
}

# A flag on a pole: a polygon with no symmetry, of radius at most 1 about 0
FLAG = np.array([[-0.45, -1.0], [-0.1, -1.0], [-0.1, 0.15], [0.75, 0.5], [-0.45, 0.95]])
FLAG = FLAG - FLAG.mean(axis=0)
FLAG = FLAG / np.max(np.linalg.norm(FLAG, axis=1))


def order(A):
    P, k = A.copy(), 1
    while not np.allclose(P, I2, atol=EPS):
        P, k = P @ A, k + 1
        assert k <= 12
    return k


class Group:
    def __init__(self, u, v, gens):
        self.u, self.v = np.asarray(u, float), None if v is None else np.asarray(v, float)
        self.reps = [(I2, _z(0))]
        for A, _ in gens:
            for w in (self.u, self.v):
                if w is not None:
                    assert self.in_lattice(A @ w), "a generator does not keep the lattice"
        i = 0
        while i < len(self.reps):
            for A, b in gens:
                R, c = self.reps[i]
                h = (A @ R, A @ c + b)
                k = self.find(h[0])
                if k < 0:
                    self.reps.append(h)
                else:
                    assert self.in_lattice(h[1] - self.reps[k][1])
            i += 1
        assert len(self.reps) <= 12

    def find(self, A):
        for k, (R, _) in enumerate(self.reps):
            if np.allclose(R, A, atol=EPS):
                return k
        return -1

    def coords(self, x):
        if self.v is None:
            return np.array([x[0] / self.u[0]]) if abs(x[1]) < EPS else None
        return np.linalg.solve(np.column_stack([self.u, self.v]), x)

    def in_lattice(self, x):
        c = self.coords(np.asarray(x, float))
        return c is not None and bool(np.all(np.abs(c - np.round(c)) < EPS))

    def translations(self, n):
        if self.v is None:
            return [k * self.u for k in range(-n, n + 1)]
        return [i * self.u + j * self.v for i in range(-n, n + 1) for j in range(-n, n + 1)]

    def elements(self, n=3):
        """The elements (A, b + t) for t = i u + j v with |i|, |j| <= n."""
        return [(A, b + t) for A, b in self.reps for t in self.translations(n)]

    def clearance(self, P, n=3):
        """For each point p of the array P, the distance from p to the nearest other point of its orbit: the least
        |g(p) - p| over the elements g other than the identity. It is 0 when p lies on a mirror or at a rotation
        centre."""
        els = [(A, c) for A, c in self.elements(n) if not (np.allclose(A, I2) and np.linalg.norm(c) < EPS)]
        As = np.array([A for A, _ in els])
        cs = np.array([c for _, c in els])
        img = np.einsum("kij,nj->kni", As, P) + cs[:, None, :]
        return np.min(np.linalg.norm(img - P[None, :, :], axis=2), axis=0)

    def best_point(self, steps=48, band=None):
        """A point near the cell at 0 that is far from the other points of its orbit, found on a grid."""
        t = np.linspace(-0.5, 0.5, steps, endpoint=False) + 0.5 / steps
        a, s = np.meshgrid(t, t)
        a, s = a.ravel(), s.ravel()
        if self.v is None:
            P = np.outer(a, self.u) + np.outer(s * band, [0.0, 1.0])
        else:
            P = np.outer(a, self.u) + np.outer(s, self.v)
        c = self.clearance(P)
        if self.v is None:
            c = np.minimum(c, 2 * (band / 2 - np.abs(P[:, 1])))
        k = int(np.argmax(c))
        return P[k], float(c[k])

    def copies(self, motif, window, n=4):
        """The images of the motif (an array of points) whose centre lies in the window (x0, x1, y0, y1), each with
        the sign of the determinant of its matrix."""
        x0, x1, y0, y1 = window
        m = motif.mean(axis=0)
        out = []
        for A, c in self.elements(n):
            q = A @ m + c
            if x0 - 0.3 <= q[0] <= x1 + 0.3 and y0 - 0.3 <= q[1] <= y1 + 0.3:
                out.append(((motif @ A.T) + c, np.linalg.det(A)))
        return out

    def axes(self, n=4):
        """The mirror lines and the glide axes, as lists of (point, direction) with each line once."""
        lines = {}
        for A, c in self.elements(n):
            if np.linalg.det(A) > 0:
                continue
            w, V = np.linalg.eigh(A)
            nrm, d = V[:, 0], V[:, 1]           # eigenvalues -1 and 1
            if d[0] < -EPS or (abs(d[0]) < EPS and d[1] < 0):
                d = -d
            nrm = np.array([-d[1], d[0]])
            off = float(c @ nrm) / 2
            key = (round(math.degrees(math.atan2(d[1], d[0])), 4) % 180, round(off, 6))
            mirror = abs(float(c @ d)) < EPS
            lines[key] = lines.get(key, False) or mirror
        mirrors, glides = [], []
        for (ang, off), m in lines.items():
            d = np.array([math.cos(math.radians(ang)), math.sin(math.radians(ang))])
            p = off * np.array([-d[1], d[0]])
            (mirrors if m else glides).append((p, d))
        return mirrors, glides

    def centres(self, n=3):
        """The rotation centres, as a dict from a point (rounded) to the largest order of a rotation about it."""
        out = {}
        for A, c in self.elements(n):
            if np.linalg.det(A) < 0 or np.allclose(A, I2, atol=EPS):
                continue
            p = np.linalg.solve(I2 - A, c)
            key = (round(float(p[0]), 6), round(float(p[1]), 6))
            out[key] = max(out.get(key, 0), order(A))
        return out

    def has_mirror_through(self, p, n=3):
        return any(np.linalg.det(A) < 0 and np.allclose(A @ p + c, p, atol=1e-6) for A, c in self.elements(n))


def wallpaper(name):
    (u, v), gens, _ = WALLPAPER[name]
    return Group(u, v, gens)


def frieze(name):
    gens, _, _ = FRIEZE[name]
    return Group(_z(1.0), None, gens)


def motif_for(g, scale=0.42, band=None, turn=20.0):
    """The flag placed at a point of the cell far from its other images, with a radius scale times that distance,
    so that no two copies meet: their centres are more than twice the radius apart."""
    p, d = g.best_point(band=band)
    r = scale * d
    assert 2 * r < d
    return FLAG @ rot(turn).T * r + p, r


def draw_copies(c, copies, edge="ink", width=0.5, light=0.0):
    """Each copy of the motif: a direct copy in a tint of the accent, a mirror image in a grey tint. light > 0 makes
    both tints lighter."""
    from mhb.figlib import tint
    for pts, det in copies:
        fill = tint("accent", 0.55 + light) if det > 0 else tint("muted", 0.65 + light * 0.8)
        c.path(list(pts), color=edge, width=width, closed=True, fill=fill)


def cell(g):
    """The corners of the cell spanned by u and v at 0."""
    return [_z(0), g.u, g.u + g.v, g.v]
