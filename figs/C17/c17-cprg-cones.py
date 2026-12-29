"""C17, Chapter 8, fig:cprg-cones. The Lorentz cone, the exponential cone and a power cone, each cut by a plane.

Each cone K is drawn as the cone over a compact base B = K cap {<e, p> = h} with e in the interior of K*. The base
is a convex region of the cutting plane; the program samples its boundary and treats the truncated cone as a convex
polyhedron: the apex 0, the triangles (0, p_i, p_i+1) and the cap B. A face is visible when its outward normal points
toward the eye. Edges between two hidden faces are dashed, and so are the parts of the axes that the body hides.

(a) L^3 = {sqrt(x^2 + y^2) <= z}, e = (0, 0, 1). (b) K_exp with e = (-1/2, 1/5, 1): the boundary rays are
(s, 1, e^s) for real s and the flat face {(x, 0, z) : x <= 0, z >= 0}, whose edges are the rays of (-1, 0, 0) and
(0, 0, 1). (c) K_alpha with alpha = 1/3 and e = (1, 1, 0): the boundary rays are (x, 1 - x, +-x^a (1 - x)^(1 - a)).
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

from mhb.figlib.tikz import FILL, tint

A3 = 1.0 / 3.0


def in_exp(p, tol=1e-9):
    x, y, z = p
    if y > tol:
        return y * math.exp(x / y) <= z + tol
    return y >= -tol and x <= tol and z >= -tol


def in_pow(p, a=A3, tol=1e-9):
    x, y, z = p
    return x >= -tol and y >= -tol and abs(z) <= max(x, 0) ** a * max(y, 0) ** (1 - a) + tol


def in_lor(p, tol=1e-9):
    return math.hypot(p[0], p[1]) <= p[2] + tol


def lorentz_base():
    return [np.array([math.cos(t), math.sin(t), 1.0]) for t in np.linspace(0, 2 * math.pi, 97)[:-1]]


E_EXP = np.array([-0.5, 0.2, 1.0])
assert -E_EXP[0] * math.exp(E_EXP[1] / E_EXP[0]) < math.e * E_EXP[2]       # e is interior to K_exp*


def exp_base():
    pts = []
    for s in np.linspace(-7, 5, 121):
        r = np.array([s, 1.0, math.exp(s)])
        pts.append(r / float(E_EXP @ r))
    a, b = np.array([-1.0, 0, 0]), np.array([0, 0, 1.0])
    pa, pb = a / float(E_EXP @ a), b / float(E_EXP @ b)
    flat = [pb + t * (pa - pb) for t in np.linspace(0, 1, 9)[1:-1]]
    return [pa] + pts + [pb] + flat, (pa, pb)


def pow_base():
    pts = []
    for x in np.linspace(0, 1, 61):
        pts.append(np.array([x, 1 - x, x ** A3 * (1 - x) ** (1 - A3)]))
    for x in np.linspace(1, 0, 61)[1:-1]:
        pts.append(np.array([x, 1 - x, -(x ** A3) * (1 - x) ** (1 - A3)]))
    return pts


for p in lorentz_base():
    assert in_lor(p)
for p in exp_base()[0]:
    assert in_exp(p) and abs(float(E_EXP @ p) - 1) < 1e-9
for p in pow_base():
    assert in_pow(p)
assert not in_exp((0.5, 0.0, 1.0)) and in_exp((-0.5, 0.0, 1.0)) and in_exp((1, 1, math.e))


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


class Body:
    """The truncated cone over the base polygon `base` (scaled by h), as a convex polyhedron."""

    def __init__(self, base, h):
        rim = []
        for p in base:
            q = h * np.asarray(p, float)
            if not rim or np.linalg.norm(q - rim[-1]) > 0.02 * h:
                rim.append(q)
        if np.linalg.norm(rim[0] - rim[-1]) < 0.02 * h:
            rim.pop()
        self.rim = rim
        n = len(rim)
        self.center = sum(rim) / n / 2.0                  # an interior point
        self.faces = [self._face([np.zeros(3), rim[i], rim[(i + 1) % n]]) for i in range(n)]
        self.cap = self._face(rim)

    def _face(self, pts):
        nrm = np.zeros(3)                                 # Newell's method
        for i in range(len(pts)):
            a, b = pts[i], pts[(i + 1) % len(pts)]
            nrm += np.array([(a[1] - b[1]) * (a[2] + b[2]), (a[2] - b[2]) * (a[0] + b[0]),
                             (a[0] - b[0]) * (a[1] + b[1])])
        nrm /= np.linalg.norm(nrm)
        if float(nrm @ (self.center - pts[0])) > 0:
            nrm = -nrm
        return (pts, nrm, float(nrm @ pts[0]))

    def inside(self, q, tol=1e-7):
        return all(float(f[1] @ q) <= f[2] + tol for f in self.faces + [self.cap])

    def hidden(self, q, eye):
        # q is hidden when a point of the ray from q toward the eye lies strictly inside the body
        for s in np.linspace(0.02, 6, 300):
            if self.inside(q + s * eye, tol=-1e-6):
                return True
        return self.inside(q, tol=-1e-6)


def draw(c, body, view, k_side, k_cap, flat_edges=(), flat_k=None, axes=(1.3, 1.3, 1.3), labels=("x", "y", "z"),
         lab_pos=("below", "below", "left")):
    eye = view.eye
    n = len(body.rim)
    vis = [float(f[1] @ eye) > 0 for f in body.faces]
    capvis = float(body.cap[1] @ eye) > 0
    # faces: the visible side triangles shaded by their normal, the flat face with its own tint, then the cap
    light = np.array([0.3, -0.5, 0.8]) / np.linalg.norm([0.3, -0.5, 0.8])
    for i, f in enumerate(body.faces):
        if vis[i]:
            flat = flat_k is not None and abs(f[1][1] + 1) < 1e-6
            k = flat_k if flat else k_side + 0.25 * (1 - abs(float(f[1] @ light)))
            q = [np.array(view.P(p)) for p in f[0]]
            g = sum(q) / 3
            q = [tuple(g + 1.04 * (x - g)) for x in q]          # a small overlap hides the seams
            c.path(q, color=None, fill=tint("accent", k), closed=True, layer=FILL)
    if capvis:
        c.region([view.P(p) for p in body.cap[0]], color="accent", k=k_cap)
    # rim edges: solid when the cap or the side triangle is visible
    for i in range(n):
        a, b = body.rim[i], body.rim[(i + 1) % n]
        dash = "solid" if (capvis or vis[i]) else "dashed"
        c.segment(view.P(a), view.P(b), color="ink", width=0.7, dash=dash)
    # silhouette generators: where the visibility of the side changes
    for i in range(n):
        if vis[i - 1] != vis[i]:
            c.segment(view.P((0, 0, 0)), view.P(body.rim[i]), color="ink", width=0.7)
    for q in flat_edges:
        i = min(range(n), key=lambda j: np.linalg.norm(body.rim[j] - q))
        dash = "solid" if (vis[i - 1] or vis[i]) else "dashed"
        c.segment(view.P((0, 0, 0)), view.P(body.rim[i]), color="ink", width=0.7, dash=dash)
    # axes: the hidden parts dashed
    for k in range(3):
        L = axes[k]
        tip = np.zeros(3)
        tip[k] = L
        ts = np.linspace(0, 1, 121)
        hid = [body.hidden(t * tip, eye) for t in ts]
        start = 0
        for j in range(1, len(ts) + 1):
            if j == len(ts) or hid[j] != hid[start]:
                p, q = ts[start] * tip, ts[j - 1] * tip
                last = j == len(ts)
                if last and not hid[start]:
                    c.arrow(view.P(p), view.P(q), color="ink", width=0.5)
                else:
                    c.segment(view.P(p), view.P(q), color="ink", width=0.5,
                              dash="dashed" if hid[start] else "solid")
                start = j
        c.label(view.P(tip), labels[k], pos=lab_pos[k], gap=2)
    c.point(view.P((0, 0, 0)), r=1.2)


V_LOR, V_EXP, V_POW = View(-60, 24), View(-25, 15), View(-15, 25)
B_LOR = Body(lorentz_base(), 1.0)
EB, (PA, PB) = exp_base()
B_EXP = Body(EB, 1.0)
B_POW = Body(pow_base(), 1.6)
assert not B_LOR.hidden(np.array([0, 0, 1.4]), V_LOR.eye) and B_LOR.hidden(np.array([0, 0, 0.5]), V_LOR.eye)

ALT = ("Three panels, each with x, y and z axes in an oblique view and a shaded solid cone with its tip at the "
       "origin, cut by a plane. Left: a round cone opening upward, cut at height 1. Middle: the exponential cone, "
       "a curved wedge with one flat triangular face in the plane y = 0, bounded by the negative x axis and the "
       "positive z axis. Right: the power cone, a cone with an egg-shaped section over the quadrant where x and y "
       "are nonnegative. Hidden edges and hidden parts of the axes are dashed.")


@figure("c17-cprg-cones", size=(FULL, 2.4), panels=3, share=False, aspect="equal", alt=ALT)
def cones(a, b, c):
    draw(a, B_LOR, V_LOR, 0.55, 0.85, axes=(1.5, 1.5, 1.6))
    a.caption = r"$\mathbb{L}^3$"
    draw(b, B_EXP, V_EXP, 0.55, 0.85, flat_edges=(PA, PB), flat_k=0.6, axes=(1.0, 1.4, 1.5))
    b.caption = r"$K_{\exp}$"
    draw(c, B_POW, V_POW, 0.55, 0.85, axes=(3.0, 2.0, 1.2), lab_pos=("left", "below", "left"))
    c.caption = r"$K_{1/3}$"
