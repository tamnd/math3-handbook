"""Shared computing for the figures of C8, Chapter 7 (no figure here).

The pendulum q' = p, p' = -sin q - c p in the units of ex:hmec-pendulum, its levels and separatrix, the disk of states
that the text carries, and the area of a polygon. Surfaces: grid, sphere, tangent_frame and the depth-sorted Scene of
figs/C8/lagmkit.py, copied here so that each chapter has its own kit. cylinder_curve draws a curve on the cylinder
T^*S^1 with its hidden part dotted.
"""

import math

import numpy as np

CENTER, RADIUS = (0.0, 1.4), 0.5
TIMES = (0.0, 1.5, 3.0, 5.0)


def rk4_step(f, z, h):
    """One step of the classical Runge-Kutta method for z' = f(z)."""
    k1 = f(z)
    k2 = f(z + h / 2 * k1)
    k3 = f(z + h / 2 * k2)
    k4 = f(z + h * k3)
    return z + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)


def rk4(f, z0, h, n):
    """n steps of length h from z0; returns the n + 1 states."""
    z = np.asarray(z0, float)
    out = [z]
    for _ in range(n):
        z = rk4_step(f, z, h)
        out.append(z)
    return np.array(out)


def energy(q, p):
    """The Hamiltonian function of the pendulum."""
    return p * p / 2 - math.cos(q)


def swing(E, n=240):
    """The closed level of the energy E, with -1 < E < 1, as points in the direction of the motion."""
    k = math.sqrt((E + 1) / 2)
    pts = [(2 * math.asin(k * math.sin(s)), 2 * k * math.cos(s)) for s in np.linspace(0, 2 * math.pi, n + 1)]
    assert all(abs(energy(q, p) - E) < 1e-12 for q, p in pts)
    return pts


def separatrix(n=240):
    """The upper half p = 2 cos(q/2) of the separatrix, from -pi to pi."""
    pts = [(q, 2 * math.cos(q / 2)) for q in np.linspace(-math.pi, math.pi, n + 1)]
    assert all(abs(energy(q, p) - 1) < 1e-12 for q, p in pts)
    return pts


def rotation(E, q0=-math.pi, q1=math.pi, n=240):
    """The upper half of the level of the energy E > 1."""
    return [(q, math.sqrt(2 * (E + math.cos(q)))) for q in np.linspace(q0, q1, n + 1)]


def down(pts):
    """The mirror image p -> -p, with the direction of the motion."""
    return [(q, -p) for q, p in pts][::-1]


def area(z):
    """The signed area of a polygon."""
    x, y = np.asarray(z, float).T
    return float(np.sum(x * np.roll(y, -1) - np.roll(x, -1) * y) / 2)


def disk(t, c=0.0, n=720):
    """The boundary of the disk of states of the text, carried over the time t with the damping c."""
    s = np.linspace(0, 2 * math.pi, n, endpoint=False)
    z = np.array([CENTER[0] + RADIUS * np.cos(s), CENTER[1] + RADIUS * np.sin(s)])
    if t > 0:
        z = rk4(lambda w: np.array([w[1], -np.sin(w[0]) - c * w[1]]), z, t / 500, 500)[-1]
    out = z.T
    assert abs(area(out) - math.pi * RADIUS**2 * math.exp(-c * t)) < 3e-4
    return out


def grid(x, u0, u1, v0, v1, nu, nv):
    """The points x(u, v) on an (nu + 1) x (nv + 1) grid of [u0, u1] x [v0, v1], of shape (nu+1, nv+1, 3)."""
    us, vs = np.linspace(u0, u1, nu + 1), np.linspace(v0, v1, nv + 1)
    return np.array([[np.asarray(x(u, v), float) for v in vs] for u in us])


def sphere(u, v, r=1.0):
    """The point of longitude u and latitude v on the sphere of radius r."""
    return r * np.array([math.cos(v) * math.cos(u), math.cos(v) * math.sin(u), math.sin(v)])


def tangent_frame(p):
    """An orthonormal basis (e1, e2) of the plane orthogonal to the unit vector p, with e1 pointing east (along
    the parallel) and e2 = p x e1 pointing north, away from the poles."""
    p = np.asarray(p, float)
    e1 = np.cross([0.0, 0.0, 1.0], p)
    if np.linalg.norm(e1) < 1e-9:
        e1 = np.array([1.0, 0.0, 0.0])
    e1 /= np.linalg.norm(e1)
    return e1, np.cross(p, e1)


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

    def surface(self, P, color="accent", edge="muted", width=0.1, k=(0.35, 0.9), skip=None, opacity=None,
                colors=None):
        """The quadrilaterals of the grid P (shape (m, n, 3)). skip(i, j) True leaves out a face, and colors(i, j),
        when given, chooses the colour of each face. opacity below 1 lets the faces behind show through."""
        from mhb.figlib.tikz import tint
        m, n = P.shape[0] - 1, P.shape[1] - 1
        for i in range(m):
            for j in range(n):
                if skip is not None and skip(i, j):
                    continue
                q = np.array([P[i, j], P[i + 1, j], P[i + 1, j + 1], P[i, j + 1]])
                nn = np.cross(q[2] - q[0], q[3] - q[1])
                ln = np.linalg.norm(nn)
                s = abs(nn @ self.light) / ln if ln > 0 else 0.5
                col = colors(i, j) if colors is not None else color
                fill = tint(col, k[1] - (k[1] - k[0]) * s)
                self.items.append((self.depth(q.mean(axis=0)), "face", (q, fill, edge, width, opacity)))

    def curve(self, pts, bias=0.03, **style):
        """A curve on or near the surface, split into pieces that take their place in the depth order."""
        pts = np.asarray(pts, float)
        for a, b in zip(pts[:-1], pts[1:]):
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


def cylinder_curve(b, cam, pts, lift=1.0, **kw):
    """The curve of the points (angle, height) on the cylinder of radius 1 about the third axis. A point with the
    angle u is (sin u, -cos u, height). The parts on the back are thin and dotted."""
    eye = cam.eye / np.linalg.norm(cam.eye)

    def front(u):
        return math.sin(u) * eye[0] - math.cos(u) * eye[1] > 0

    runs, cur = [], [pts[0]]
    for z in pts[1:]:
        if front(z[0]) != front(cur[-1][0]):
            runs.append(cur)
            cur = [cur[-1]]
        cur.append(z)
    runs.append(cur)
    for run in runs:
        if len(run) < 2:
            continue
        xyz = [np.array([lift * math.sin(u), -lift * math.cos(u), h]) for u, h in run]
        if front(run[len(run) // 2][0]):
            b.path(xyz, **kw)
        else:
            b.path(xyz, **{**kw, "width": 0.4, "dash": "hidden"})
