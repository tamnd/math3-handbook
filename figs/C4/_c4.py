"""C4, helpers shared by the figure programs of C4: Python copies of programs of examples/C4/convex (the convex hull
of points in the plane by Andrew's monotone chain, and the vertices of a small polyhedron by the enumeration of
active sets in exact rational arithmetic), and the clipping of a convex polygon to a box."""

from fractions import Fraction
from itertools import combinations


def cross(o, a, b):
    """The z-component of (a - o) x (b - o): positive when o, a, b turn counterclockwise."""
    return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])


def hull2d(pts):
    """The vertices of the convex hull, counterclockwise from the lowest point on the left (as Hull2D in Go)."""
    p = sorted(set(pts))
    if len(p) < 3:
        return p
    h = []
    for q in p:
        while len(h) >= 2 and cross(h[-2], h[-1], q) <= 0:
            h.pop()
        h.append(q)
    lower = len(h) + 1
    for q in reversed(p[:-1]):
        while len(h) >= lower and cross(h[-2], h[-1], q) <= 0:
            h.pop()
        h.append(q)
    return h[:-1]


def solve(M, r):
    """The solution of the square system M x = r over the rationals, or None when M is singular."""
    n = len(M)
    G = [[Fraction(v) for v in row] + [Fraction(r[i])] for i, row in enumerate(M)]
    for c in range(n):
        p = next((i for i in range(c, n) if G[i][c] != 0), None)
        if p is None:
            return None
        G[c], G[p] = G[p], G[c]
        G[c] = [v / G[c][c] for v in G[c]]
        for i in range(n):
            if i != c and G[i][c] != 0:
                f = G[i][c]
                G[i] = [a - f * b for a, b in zip(G[i], G[c])]
    return tuple(G[i][n] for i in range(n))


def vertices(A, b):
    """The vertices of {x : Ax <= b} (as Vertices in Go): solve each set of n active rows, keep the feasible
    solutions. Returns the vertices in the order found and the number of row sets tried."""
    n = len(A[0])
    out, tried = [], 0
    for rows in combinations(range(len(A)), n):
        tried += 1
        x = solve([A[i] for i in rows], [b[i] for i in rows])
        if x is None or any(sum(a * v for a, v in zip(A[i], x)) > b[i] for i in range(len(A))):
            continue
        if x not in out:
            out.append(x)
    return out, tried


def active(A, b, x):
    """The rows of Ax <= b that hold with equality at x."""
    return {i for i in range(len(A)) if sum(a * v for a, v in zip(A[i], x)) == b[i]}


def clip(poly, x0, x1, y0, y1):
    """The convex polygon poly clipped to the box [x0, x1] x [y0, y1] (Sutherland and Hodgman)."""
    def cut(pts, inside, meet):
        out = []
        for i, p in enumerate(pts):
            q = pts[(i + 1) % len(pts)]
            if inside(p):
                out.append(p)
                if not inside(q):
                    out.append(meet(p, q))
            elif inside(q):
                out.append(meet(p, q))
        return out

    def at_x(x):
        return lambda p, q: (x, p[1] + (q[1] - p[1]) * (x - p[0]) / (q[0] - p[0]))

    def at_y(y):
        return lambda p, q: (p[0] + (q[0] - p[0]) * (y - p[1]) / (q[1] - p[1]), y)

    pts = [tuple(map(float, p)) for p in poly]
    pts = cut(pts, lambda p: p[0] >= x0, at_x(x0))
    pts = cut(pts, lambda p: p[0] <= x1, at_x(x1))
    pts = cut(pts, lambda p: p[1] >= y0, at_y(y0))
    pts = cut(pts, lambda p: p[1] <= y1, at_y(y1))
    return pts
