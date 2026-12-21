"""Helpers for the figures of G3 Curves and Surfaces.

Curves: the Frenet frame, the curvature and the torsion from the first three derivatives, central differences for
the derivatives, and the classical Runge-Kutta method for the Frenet system with a repair of the frame by the
Gram-Schmidt process. These are the methods of examples/G3/frenet (alg:scv-frame and alg:scv-rebuild).

Plane curves: the signed curvature, the rotation index from the turning angles of sampled tangents, and the length
and the area of a closed polygon, as in examples/G3/planecurve (alg:gpc-rotation-index and alg:gpc-isoperimetric).

Surfaces: a grid of points from a parametrization, and a Scene that draws shaded quadrilaterals of a surface, curves
on it, arrows and dots in one depth order (the painter's method: from back to front by the depth of each piece, with
the shade of a face from the angle between its normal and a light). The order is right for the smooth surfaces of
the book on fine grids; a piece of a curve gets a small bias toward the eye, so that it shows on its own face.
"""

import numpy as np


def frame_of(d1, d2, d3):
    """The frame T, N, B and the numbers kappa, tau from the derivatives d1, d2, d3 of a curve at one parameter."""
    d1, d2, d3 = (np.asarray(d, float) for d in (d1, d2, d3))
    v = np.linalg.norm(d1)
    c = np.cross(d1, d2)
    cn = np.linalg.norm(c)
    T = d1 / v
    B = c / cn
    N = np.cross(B, T)
    return T, N, B, cn / v ** 3, float(c @ d3) / cn ** 2


def derivs(g, t, h=1e-3):
    """Central differences for the first three derivatives of the curve g at t, with errors of order h^2."""
    p2, p1, p0, m1, m2 = (np.asarray(g(t + k * h), float) for k in (2, 1, 0, -1, -2))
    return (p1 - m1) / (2 * h), (p1 - 2 * p0 + m1) / h ** 2, (p2 - 2 * p1 + 2 * m1 - m2) / (2 * h ** 3)


def _rate(x, k, t):
    P, T, N, B = x
    return np.array([T, k * N, -k * T + t * B, -t * N])


def repair(x):
    """Make the frame of the state x = (P, T, N, B) orthonormal again: Gram-Schmidt on T, N and B = T x N."""
    P, T, N, _ = x
    T = T / np.linalg.norm(T)
    N = N - (N @ T) * T
    N = N / np.linalg.norm(N)
    return np.array([P, T, N, np.cross(T, N)])


def drift(x):
    """The largest entry of |F F^T - I| for the frame F = (T, N, B) of the state x."""
    F = np.asarray(x)[1:]
    return float(np.abs(F @ F.T - np.eye(3)).max())


def rebuild(kappa, tau, L, n, x0=None, fix=True):
    """The states (P, T, N, B) at s = 0, h, ..., L of the Frenet system with curvature kappa and torsion tau, by n
    steps of the classical Runge-Kutta method from x0 (the origin with the standard frame by default)."""
    x = np.array([[0, 0, 0], [1, 0, 0], [0, 1, 0], [0, 0, 1]], float) if x0 is None else np.asarray(x0, float)
    h = L / n
    out = [x]
    for i in range(n):
        s = i * h
        k1 = _rate(x, kappa(s), tau(s))
        k2 = _rate(x + h / 2 * k1, kappa(s + h / 2), tau(s + h / 2))
        k3 = _rate(x + h / 2 * k2, kappa(s + h / 2), tau(s + h / 2))
        k4 = _rate(x + h * k3, kappa(s + h), tau(s + h))
        x = x + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        if fix:
            x = repair(x)
        out.append(x)
    return np.array(out)


def plane_kappa(g, t, h=1e-4):
    """The signed curvature det(g', g'')/|g'|^3 of the plane curve g at t, by central differences."""
    p1, p0, m1 = (np.asarray(g(t + k * h), float) for k in (1, 0, -1))
    d1 = (p1 - m1) / (2 * h)
    d2 = (p1 - 2 * p0 + m1) / h ** 2
    return float(d1[0] * d2[1] - d1[1] * d2[0]) / float(np.hypot(*d1)) ** 3


def turning(vs):
    """The turning angles in (-pi, pi] from each vector of the closed list vs to the next one."""
    vs = np.asarray(vs, float)
    a, b = vs, np.roll(vs, -1, axis=0)
    return np.arctan2(a[:, 0] * b[:, 1] - a[:, 1] * b[:, 0], (a * b).sum(axis=1))


def rotation_index(g, a, b, n=4000, h=1e-5):
    """The rotation index of the closed curve g on [a, b], from n sampled tangent vectors."""
    ts = np.linspace(a, b, n, endpoint=False)
    vs = [(np.asarray(g(t + h), float) - np.asarray(g(t - h), float)) for t in ts]
    return turning(vs).sum() / (2 * np.pi)


def poly_length(pts):
    """The length of the closed polygon through pts."""
    pts = np.asarray(pts, float)
    return float(np.linalg.norm(np.roll(pts, -1, axis=0) - pts, axis=1).sum())


def poly_area(pts):
    """The signed area of the closed polygon through pts, positive when it runs counterclockwise."""
    x, y = np.asarray(pts, float).T
    return float((x * np.roll(y, -1) - np.roll(x, -1) * y).sum() / 2)


def grid(x, u0, u1, v0, v1, nu, nv):
    """The points x(u, v) on an (nu + 1) x (nv + 1) grid of [u0, u1] x [v0, v1], as an array of shape (nu+1, nv+1, 3)."""
    us, vs = np.linspace(u0, u1, nu + 1), np.linspace(v0, v1, nv + 1)
    return np.array([[np.asarray(x(u, v), float) for v in vs] for u in us])


def partials(x, u, v, h=1e-5):
    """The partial derivatives x_u and x_v by central differences."""
    xu = (np.asarray(x(u + h, v), float) - np.asarray(x(u - h, v), float)) / (2 * h)
    xv = (np.asarray(x(u, v + h), float) - np.asarray(x(u, v - h), float)) / (2 * h)
    return xu, xv


def unit_normal(x, u, v, h=1e-5):
    xu, xv = partials(x, u, v, h)
    n = np.cross(xu, xv)
    return n / np.linalg.norm(n)


class Scene:
    """Pieces in space on one panel, drawn from back to front when draw() is called."""

    def __init__(self, ax, light=(-0.45, -0.25, 0.85)):
        self.ax = ax
        ax.P(np.zeros(3))
        self.cam = ax.camera
        c = self.cam
        L = light[0] * c.right + light[1] * c.eye + light[2] * c.up + 0.6 * c.eye
        self.light = L / np.linalg.norm(L)
        self.items = []

    def depth(self, p):
        return float(self.cam.depth(np.asarray(p, float)))

    def surface(self, P, color="accent", edge="muted", width=0.1, k=(0.35, 0.9), skip=None, opacity=None, cull=0):
        """The quadrilaterals of the grid P (shape (m, n, 3)). skip(i, j) True leaves out a face. opacity below 1
        lets the faces behind show through. cull = 1 (or -1) leaves out the faces whose normal
        (q2 - q0) x (q3 - q1) (or its negative) points away from the eye: on a closed surface seen from outside, with
        that normal pointing out, they are hidden in any case."""
        from mhb.figlib.tikz import tint
        m, n = P.shape[0] - 1, P.shape[1] - 1
        for i in range(m):
            for j in range(n):
                if skip is not None and skip(i, j):
                    continue
                q = np.array([P[i, j], P[i + 1, j], P[i + 1, j + 1], P[i, j + 1]])
                nn = np.cross(q[2] - q[0], q[3] - q[1])
                if cull and cull * (nn @ self.cam.eye) < 0:
                    continue
                ln = np.linalg.norm(nn)
                s = abs(nn @ self.light) / ln if ln > 0 else 0.5
                fill = tint(color, k[1] - (k[1] - k[0]) * s)
                self.items.append((self.depth(q.mean(axis=0)), "face", (q, fill, edge, width, opacity)))

    def curve(self, pts, bias=0.03, **style):
        """A curve on or near the surface, split into pieces that take their place in the depth order."""
        pts = np.asarray(pts, float)
        for a, b in zip(pts[:-1], pts[1:]):
            self.items.append((self.depth((a + b) / 2) + bias, "path", ([a, b], style)))

    def curve_front(self, pts, normals, bias=0.03, margin=0.0, **style):
        """The pieces of a curve on a closed surface drawn with cull, where the outer unit normal at both ends of the
        piece points toward the eye (n . eye > -margin). The other pieces are hidden by the surface, and the culled
        faces cannot hide them. A small margin keeps the pieces just past the outline, so that a curve along the
        outline does not break up."""
        pts = np.asarray(pts, float)
        ok = [float(np.asarray(nv, float) @ self.cam.eye) > -margin for nv in normals]
        for a, b, oa, ob in zip(pts[:-1], pts[1:], ok[:-1], ok[1:]):
            if oa and ob:
                self.items.append((self.depth((a + b) / 2) + bias, "path", ([a, b], style)))

    def arrow(self, p, q, bias=0.05, **style):
        p, q = np.asarray(p, float), np.asarray(q, float)
        self.items.append((max(self.depth(p), self.depth(q)) + bias, "arrow", (p, q, style)))

    def dot(self, p, r=0.03, color="ink", bias=0.06):
        """A filled dot of radius r (in the units of space) facing the eye."""
        p = np.asarray(p, float)
        ts = np.linspace(0, 2 * np.pi, 17)[:-1]
        ring = [p + r * (np.cos(t) * self.cam.right + np.sin(t) * self.cam.up) for t in ts]
        self.items.append((self.depth(p) + bias, "dot", (ring, color)))

    def draw(self):
        from mhb.figlib.tikz import tc
        for _, kind, data in sorted(self.items, key=lambda it: it[0]):
            if kind == "face":
                q, fill, edge, width, opacity = data
                self.ax.path(q, color=edge, width=width, closed=True, fill=fill, opacity=opacity)
            elif kind == "path":
                pts, style = data
                self.ax.path(pts, **style)
            elif kind == "arrow":
                p, q, style = data
                self.ax.arrow(p, q, **style)
            else:
                ring, color = data
                self.ax.path(ring, color=None, closed=True, fill=tc(color))
        self.items = []
