"""Helpers for the figures of G3, Chapter 10 (the global Gauss-Bonnet theorem): closed triangle meshes of implicit
surfaces by marching tetrahedra, surfaces of each genus, the counts V - E + F, the angle defects, and the voxel
meshes Slab(g) of examples/G3/mesh."""

import math

import numpy as np

# The six tetrahedra of a cube around its diagonal from the corner 0 to the corner 7. The corner (i, j, k) of the
# cube has the number i + 2j + 4k.
_TETS = [(0, 1, 3, 7), (0, 3, 2, 7), (0, 2, 6, 7), (0, 6, 4, 7), (0, 4, 5, 7), (0, 5, 1, 7)]
_CORNERS = [(i, j, k) for k in (0, 1) for j in (0, 1) for i in (0, 1)]


def gradient(f, p, h=1e-5):
    p = np.asarray(p, float)
    return np.array([(f(p + h * e) - f(p - h * e)) / (2 * h) for e in np.eye(3)])


def implicit_mesh(f, box, h, project=True):
    """A closed triangle mesh (V, T) of the surface f = 0 inside the box ((x0, x1), (y0, y1), (z0, z1)), by marching
    tetrahedra on a grid of step about h. f < 0 is the inside. Each vertex lies on an edge of the grid, and it is
    shared by all triangles that meet that edge, so V - E + F is the Euler characteristic of the mesh. The triangles
    are oriented by the gradient of f, the outer normal. With project, each vertex moves to f = 0 by Newton steps
    along the gradient."""
    axes = [np.linspace(a, b, max(2, int(round((b - a) / h))) + 1) for a, b in box]
    X, Y, Z = np.meshgrid(*axes, indexing="ij")
    F = np.vectorize(lambda x, y, z: f(np.array([x, y, z])))(X, Y, Z)
    F = np.where(F == 0, 1e-12, F)
    nx, ny, nz = F.shape
    index, V, T = {}, [], []

    def vertex(a, b):
        key = (min(a, b), max(a, b))
        if key not in index:
            pa, pb = np.array([axes[0][a[0]], axes[1][a[1]], axes[2][a[2]]]), np.array(
                [axes[0][b[0]], axes[1][b[1]], axes[2][b[2]]])
            fa, fb = F[a], F[b]
            index[key] = len(V)
            V.append(pa + fa / (fa - fb) * (pb - pa))
        return index[key]

    for i in range(nx - 1):
        for j in range(ny - 1):
            for k in range(nz - 1):
                cube = F[i:i + 2, j:j + 2, k:k + 2]
                if cube.min() > 0 or cube.max() < 0:
                    continue
                corner = [(i + a, j + b, k + c) for a, b, c in _CORNERS]
                for tet in _TETS:
                    g = [corner[t] for t in tet]
                    inside = [q for q in g if F[q] < 0]
                    outside = [q for q in g if F[q] > 0]
                    if len(inside) in (0, 4):
                        continue
                    if len(inside) == 1:
                        T.append([vertex(inside[0], o) for o in outside])
                    elif len(inside) == 3:
                        T.append([vertex(q, outside[0]) for q in inside])
                    else:
                        a, b = inside
                        c, d = outside
                        T.append([vertex(a, c), vertex(a, d), vertex(b, d)])
                        T.append([vertex(a, c), vertex(b, d), vertex(b, c)])
    V = np.array(V)
    if project:
        for n in range(len(V)):
            p = V[n]
            for _ in range(3):
                gr = gradient(f, p)
                p = p - f(p) * gr / (gr @ gr)
            V[n] = p
    T = np.array(T)
    for n, t in enumerate(T):
        a, b, c = V[t]
        if np.cross(b - a, c - a) @ gradient(f, (a + b + c) / 3) < 0:
            T[n] = t[[0, 2, 1]]
    return V, T


def smin(a, b, k):
    """A smooth minimum of a and b that differs from min(a, b) only where |a - b| < k."""
    t = max(k - abs(a - b), 0.0) / k
    return min(a, b) - t * t * k / 4


def genus_surface(g, R=1.0, r=0.38, k=0.3):
    """The function f with f = 0 a closed surface of genus g: a sphere of radius 1 for g = 0, and for g >= 1 the
    smooth union of g tori with the radii R, r and the centres (2Rj, 0, 0), j = 0, ..., g - 1, so that each torus
    touches the next. It returns f and a box that contains the surface."""
    if g == 0:
        return (lambda p: float(p @ p) - 1.0), ((-1.2, 1.2),) * 3

    def f(p):
        d = None
        for j in range(g):
            x = p[0] - 2 * R * j
            e = math.hypot(math.hypot(x, p[1]) - R, p[2]) - r
            d = e if d is None else smin(d, e, k)
        return d

    m = R + r + 0.15
    return f, ((-m, 2 * R * (g - 1) + m), (-m, m), (-r - 0.15, r + 0.15))


def edges(T):
    return {tuple(sorted((int(t[a]), int(t[b])))) for t in T for a, b in ((0, 1), (1, 2), (2, 0))}


def closed(T):
    count = {}
    for t in T:
        for a, b in ((0, 1), (1, 2), (2, 0)):
            e = tuple(sorted((int(t[a]), int(t[b]))))
            count[e] = count.get(e, 0) + 1
    return all(n == 2 for n in count.values())


def euler(V, T):
    """V - E + F of the mesh."""
    return len(V) - len(edges(T)) + len(T)


def defects(V, T):
    """The angle defects 2 pi - (sum of the angles at the vertex) of the vertices of a closed mesh."""
    V = np.asarray(V, float)
    d = np.full(len(V), 2 * math.pi)
    for t in T:
        for a in range(3):
            p, q, s = V[t[a]], V[t[(a + 1) % 3]], V[t[(a + 2) % 3]]
            u, w = q - p, s - p
            d[t[a]] -= math.atan2(np.linalg.norm(np.cross(u, w)), u @ w)
    return d


def slab(g):
    """Slab(g) of examples/G3/mesh/topology.go: the boundary of the unit cubes (i, j, 0), 0 <= i < 3,
    0 <= j < 2g + 1, without the cubes (1, 2k + 1), as triangles oriented by the outer normal."""
    def full(c):
        i, j, k = c
        return 0 <= i < 3 and 0 <= j < 2 * g + 1 and k == 0 and not (i == 1 and j % 2 == 1)

    index, V, T = {}, [], []

    def vertex(p):
        p = tuple(p)
        if p not in index:
            index[p] = len(V)
            V.append(p)
        return index[p]

    for i in range(3):
        for j in range(2 * g + 1):
            cell = (i, j, 0)
            if not full(cell):
                continue
            for a in range(3):
                for s in (1, -1):
                    nb = list(cell)
                    nb[a] += s
                    if full(nb):
                        continue
                    b, c = (a + 1) % 3, (a + 2) % 3

                    def corner(db, dc):
                        p = list(cell)
                        if s > 0:
                            p[a] += 1
                        p[b] += db
                        p[c] += dc
                        return vertex(p)

                    q = [corner(0, 0), corner(1, 0), corner(1, 1), corner(0, 1)]
                    if s < 0:
                        q[1], q[3] = q[3], q[1]
                    T += [[q[0], q[1], q[2]], [q[0], q[2], q[3]]]
    return np.array(V, float), np.array(T)


def draw_mesh(scene, V, T, color="accent", edge=None, width=0.05, k=(0.3, 0.9), opacity=None, colors=None,
              cull=False):
    """The triangles of the mesh on the scene, shaded by the light of the scene. With edge None each triangle gets an
    edge in its own fill colour, so that no gaps show between the triangles. colors, a list with one colour for each
    triangle, overrides color. With cull True, the mesh must be oriented outward and closed, and the triangles that
    face away from the eye are left out: they are hidden in any case."""
    from mhb.figlib.tikz import tint
    for n, t in enumerate(T):
        if colors is not None:
            color = colors[n]
        q = V[t]
        n = np.cross(q[1] - q[0], q[2] - q[0])
        if cull and n @ scene.cam.eye < 0:
            continue
        ln = np.linalg.norm(n)
        s = abs(n @ scene.light) / ln if ln > 0 else 0.5
        fill = tint(color, k[1] - (k[1] - k[0]) * s)
        scene.items.append((scene.depth(q.mean(axis=0)), "face", (q, fill, edge or fill, width, opacity)))


def implicit_k(f, p, h=1e-3):
    """The Gauss curvature of the surface f = 0 at its point p: grad f^T adj(Hess f) grad f / |grad f|^4, with the
    derivatives by central differences."""
    p = np.asarray(p, float)
    g = gradient(f, p, h)
    H = np.array([(gradient(f, p + h * e, h) - gradient(f, p - h * e, h)) / (2 * h) for e in np.eye(3)])
    H = (H + H.T) / 2
    adj = np.array([[H[(i + 1) % 3, (j + 1) % 3] * H[(i + 2) % 3, (j + 2) % 3]
                     - H[(i + 1) % 3, (j + 2) % 3] * H[(i + 2) % 3, (j + 1) % 3] for i in range(3)] for j in range(3)])
    return float(g @ adj @ g) / float(g @ g) ** 2
