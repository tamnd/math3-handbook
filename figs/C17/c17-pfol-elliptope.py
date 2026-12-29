"""C17, Chapter 12, fig:pfol-elliptope. The central path of min 2a + 2b + 4c over the 3 x 3 correlation matrices.

The drawing of the body is the one of fig:cprg-elliptope (Chapter 8); its notes follow. The path is computed by
damped Newton steps on t <C, X> - log det X, warm started along a geometric grid of t. It runs from the analytic
centre I (the origin) to the unique solution (-1/4, -1/4, -7/8), where det X = 0 and the rank is 2.

The matrix X = [[1, a, b], [a, 1, c], [b, c, 1]] is positive semidefinite exactly when |a|, |b|, |c| <= 1 and
det X = 1 - a^2 - b^2 - c^2 + 2abc >= 0. The four points of rank 1 are (1, 1, 1), (1, -1, -1), (-1, 1, -1) and
(-1, -1, 1); the six segments between them lie in the boundary and split it into four curved faces. The program
meshes each face by the radial projection of a triangle of the tetrahedron with these vertices: a point p of the
triangle goes to r(p) p / |p|, where r is the radial function of the body, found by bisection. A small triangle of
the mesh is visible when its outward normal points toward the eye. Each face has its own tint. The outline is the
convex hull of the projected points of a finer mesh, since the body is convex. An edge is solid
where a mesh triangle next to it is visible, and dashed otherwise; so are the parts of the axes inside the body.
"""

import itertools
import math

import numpy as np

from mhb.figlib import FULL, figure

from mhb.figlib.tikz import FILL, tint


def mat(p):
    a, b, c = p
    return np.array([[1.0, a, b], [a, 1.0, c], [b, c, 1.0]])


def inside(p, tol=0.0):
    return float(np.linalg.eigvalsh(mat(p))[0]) >= tol


def to_boundary(p):
    d = np.asarray(p, float) / np.linalg.norm(p)
    lo, hi = 0.0, 2.0
    for _ in range(42):
        mid = (lo + hi) / 2
        if inside(mid * d):
            lo = mid
        else:
            hi = mid
    return lo * d


VERTS = [np.array(v, float) for v in [(1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1)]]
for v in VERTS:
    assert inside(v, -1e-12) and np.linalg.matrix_rank(mat(v)) == 1
for v, w in itertools.combinations(VERTS, 2):           # the edges lie in the boundary
    for t in np.linspace(0, 1, 11):
        p = (1 - t) * v + t * w
        assert abs(np.linalg.det(mat(p))) < 1e-12
        if 0 < t < 1:
            assert np.linalg.norm(to_boundary(p) - p) < 1e-9
OPT = np.array([-0.25, -0.25, -0.875])
assert abs(np.linalg.det(mat(OPT))) < 1e-12 and np.linalg.matrix_rank(mat(OPT)) == 2
COST = np.array([2.0, 2.0, 4.0])                         # <C, X> = 2a + 2b + 4c for C = [[0,1,1],[1,0,2],[1,2,0]]


def centre(t, p):
    """The point x(t) of the central path: the minimizer of t <COST, p> - log det X, by damped Newton from p."""
    for _ in range(200):
        a, b, c = p
        D = float(np.linalg.det(mat(p)))
        dD = np.array([-2 * a + 2 * b * c, -2 * b + 2 * a * c, -2 * c + 2 * a * b])
        ddD = np.array([[-2, 2 * c, 2 * b], [2 * c, -2, 2 * a], [2 * b, 2 * a, -2]], float)
        g = t * COST - dD / D
        H = -ddD / D + np.outer(dD, dD) / D**2
        d = -np.linalg.solve(H, g)
        lam = math.sqrt(max(0.0, float(-g @ d)))
        p = p + d / (1 + lam) if lam > 0.25 else p + d
        if lam < 1e-11:
            break
    assert inside(p, 1e-14)
    return p


TS = np.geomspace(1e-3, 1e5, 240)
PATH = [np.zeros(3)]
for t in TS:
    PATH.append(centre(t, PATH[-1]))
assert np.linalg.norm(PATH[1]) < 1e-2                      # the path starts at the analytic centre I
assert float(COST @ PATH[-1]) + 4.5 <= 3 / TS[-1] + 1e-9   # the gap is at most nu / t with nu = 3
assert np.linalg.norm(PATH[-1] - OPT) < 1e-2

N = 26


def hull(points):
    """The corners of the convex hull of points in the plane, in order (monotone chain)."""
    points = sorted(set(points))
    chains = []
    for run in (points, points[::-1]):
        chain = []
        for p in run:
            while len(chain) > 1 and ((chain[-1][0] - chain[-2][0]) * (p[1] - chain[-2][1])
                                      - (chain[-1][1] - chain[-2][1]) * (p[0] - chain[-2][0])) <= 0:
                chain.pop()
            chain.append(p)
        chains += chain[:-1]
    return chains


def face_mesh(m, N=N):
    """The mesh of the face opposite VERTS[m]: points P[i][j] and small triangles as index triples."""
    a, b, c = [VERTS[k] for k in range(4) if k != m]
    pts = {}
    for i in range(N + 1):
        for j in range(N + 1 - i):
            p = a + (b - a) * i / N + (c - a) * j / N
            on_edge = i == 0 or j == 0 or i + j == N
            pts[i, j] = p if on_edge else to_boundary(p)
    tris = []
    for i in range(N):
        for j in range(N - i):
            tris.append(((i, j), (i + 1, j), (i, j + 1)))
            if i + j + 1 < N:
                tris.append(((i + 1, j), (i + 1, j + 1), (i, j + 1)))
    return pts, tris


class View:
    def __init__(self, az, el):
        a, e = math.radians(az), math.radians(el)
        self.eye = np.array([math.cos(e) * math.cos(a), math.cos(e) * math.sin(a), math.sin(e)])
        self.right = np.cross([0.0, 0.0, 1.0], self.eye)
        self.right /= np.linalg.norm(self.right)
        self.up = np.cross(self.eye, self.right)

    def P(self, p):
        p = np.asarray(p, float)
        return (float(p @ self.right), float(p @ self.up))


def normal(p, q, r):
    n = np.cross(q - p, r - p)
    n /= np.linalg.norm(n)
    return n if float(n @ (p + q + r)) > 0 else -n      # the origin is inside: point outward


def on_edge(key, v, w):
    """Whether both ends of the mesh segment `key` lie on the segment from v to w."""
    for x in key:
        x = np.array(x)
        t = float((x - v) @ (w - v)) / float((w - v) @ (w - v))
        if not (-1e-9 <= t <= 1 + 1e-9 and np.linalg.norm(v + t * (w - v) - x) < 1e-7):
            return False
    return True


def hidden(q, eye):
    """q is hidden when it is inside the body or the ray from q toward the eye meets the interior."""
    if inside(q, 1e-6):
        return True
    return any(inside(q + s * eye, 1e-6) for s in np.linspace(0.02, 4, 200))


V = View(-128, 22)
LIGHT = np.array([0.3, -0.6, 0.75]) / np.linalg.norm([0.3, -0.6, 0.75])
FACES = [face_mesh(m) for m in range(4)]
FACE_K = [0.88, 0.74, 0.6, 0.67]                         # the tint of the face opposite VERTS[m]
assert not hidden(1.0005 * OPT, V.eye)                   # the solution lies on a visible face

ALT = ("A rounded tetrahedron in an oblique view with axes a, b and c. Its four corners are the points (1, 1, 1), "
       "(1, -1, -1), (-1, 1, -1) and (-1, -1, 1), and the six straight edges between them lie on its curved "
       "surface. Each curved face has its own shade; hidden edges and the parts of the axes inside the body are "
       "dashed. A dashed curve, the central path, runs inside the body from the origin, marked I, to a dot at the point "
       "(-1/4, -1/4, -7/8) on the face that looks toward the viewer.")


@figure("c17-pfol-elliptope", size=(FULL, 3.0), panels=1, share=False, aspect="equal", alt=ALT)
def elliptope(c):
    eye = V.eye
    edge_vis = {}            # a mesh segment on a tetrahedron edge -> seen from some triangle next to it
    for m, (pts, tris) in enumerate(FACES):
        vis = {}
        for t in tris:
            p, q, r = (pts[k] for k in t)
            v = float(normal(p, q, r) @ eye) > 0
            vis[t] = v
            if v:
                s = [np.array(V.P(x)) for x in (p, q, r)]
                g = sum(s) / 3
                c.path([tuple(g + 1.08 * (x - g)) for x in s], color=None, fill=tint("accent", FACE_K[m]),
                       closed=True, layer=FILL)
        # the segments of the mesh on a tetrahedron edge belong to one triangle only
        owner = {}
        for t in tris:
            for u, w in ((t[0], t[1]), (t[1], t[2]), (t[2], t[0])):
                owner.setdefault(frozenset((u, w)), []).append(t)
        for seg, ts in owner.items():
            u, w = tuple(seg)
            if len(ts) == 1:
                key = frozenset((tuple(np.round(pts[u], 9)), tuple(np.round(pts[w], 9))))
                edge_vis[key] = edge_vis.get(key, False) or vis[ts[0]]
    outline = hull([V.P(p) for m in range(4) for p in face_mesh(m, 90)[0].values()])
    c.path(outline, color="ink", width=0.8, closed=True)
    # each edge of the tetrahedron is solid or dashed as a whole, by the majority of its mesh segments
    for v, w in itertools.combinations(range(4), 2):
        segs = [key for key in edge_vis if on_edge(key, VERTS[v], VERTS[w])]
        seen = sum(edge_vis[key] for key in segs) * 2 >= len(segs)
        c.segment(V.P(VERTS[v]), V.P(VERTS[w]), color="ink", width=0.8, dash="solid" if seen else "dashed")
    # the axes from 0 to 1.6, hidden parts dashed
    for k, name in enumerate("abc"):
        e = np.zeros(3)
        e[k] = 1.0
        ts = np.linspace(0, 1.6, 97)
        hid = [hidden(t * e, eye) for t in ts]
        start = 0
        for j in range(1, len(ts) + 1):
            if j == len(ts) or hid[j] != hid[start]:
                p, q = ts[start] * e, ts[j - 1] * e
                if j == len(ts) and not hid[start]:
                    c.arrow(V.P(p), V.P(q), color="ink", width=0.5)
                else:
                    c.segment(V.P(p), V.P(q), color="ink", width=0.5, dash="dashed" if hid[start] else "solid")
                start = j
        c.label(V.P(1.6 * e), name, pos={"a": "right", "b": "left", "c": "left"}[name], gap=3)
    for v, pos in zip(VERTS, ["above", "right", "left", "front"]):
        lab = "(" + ", ".join("1" if x > 0 else "-1" for x in v) + ")"
        if pos == "front":       # this corner lies in front of the body: its label stands on the face below it, beside the path, with a leader
            x, y = V.P(v)
            c.segment((x - 0.025, y - 0.05), (x - 0.28, y - 0.56), color="muted", width=0.5)
            c.point((x, y), "", pos="below")
            c.label((x - 0.3, y - 0.56), lab, pos="below", gap=2)
        else:
            c.point(V.P(v), lab, pos=pos)
    c.path([V.P(p) for p in PATH], color="ink", width=1.2, dash="dashed")
    c.point(V.P(np.zeros(3)), "I", pos="below right")
    c.point(V.P(OPT), "", pos="below")
