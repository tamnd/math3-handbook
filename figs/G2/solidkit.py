"""Shared data for the figures of G2, Chapter 3 (no figure here): the five Platonic solids from the coordinates of
Section 3.3, their faces, and the drawing of a convex solid seen from a camera, with its hidden edges dashed.

The faces are computed from the vertices: a face is a plane through three vertices with all the vertices on one
side. The module checks the counts V, E, F and the Schläfli symbol of each solid, so a figure cannot draw a solid
that disagrees with the text.
"""

import itertools
import math

import numpy as np

PHI = (1 + math.sqrt(5)) / 2


def eye(view):
    """The unit vector from the target toward the eye of the camera with view = (azimuth, elevation)."""
    a, e = math.radians(view[0]), math.radians(view[1])
    return np.array([math.cos(e) * math.cos(a), math.cos(e) * math.sin(a), math.sin(e)])


def _cyclic(p):
    x, y, z = p
    return [(x, y, z), (z, x, y), (y, z, x)]


def _signs(p):
    """All the points got from p by changing the signs of its nonzero coordinates."""
    out = set()
    for s in itertools.product((1, -1), repeat=3):
        out.add(tuple(float(a * b) if b != 0 else 0.0 for a, b in zip(s, p)))
    return sorted(out)


def vertices(name):
    """The vertices of the solid in the coordinates of the text (Section 3.3)."""
    if name == "tetrahedron":
        pts = [(1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1)]
    elif name == "cube":
        pts = _signs((1, 1, 1))
    elif name == "octahedron":
        pts = [q for p in _cyclic((1, 0, 0)) for q in _signs(p)]
    elif name == "icosahedron":
        pts = [q for p in _cyclic((0, 1, PHI)) for q in _signs(p)]
    elif name == "dodecahedron":
        pts = _signs((1, 1, 1)) + [q for p in _cyclic((0, PHI, 1 / PHI)) for q in _signs(p)]
    else:
        raise ValueError(name)
    return np.array(pts, float)


def faces(V, tol=1e-9):
    """The faces of the convex hull of V, each a list of vertex indices in counterclockwise order seen from outside."""
    out, seen = [], set()
    for i, j, k in itertools.combinations(range(len(V)), 3):
        n = np.cross(V[j] - V[i], V[k] - V[i])
        if np.linalg.norm(n) < tol:
            continue
        n = n / np.linalg.norm(n)
        d = V @ n - V[i] @ n
        if (d > tol).any() and (d < -tol).any():
            continue
        if (d > tol).any():
            n = -n
        on = tuple(int(t) for t in np.flatnonzero(abs(d) < tol))
        if on in seen:
            continue
        seen.add(on)
        c = V[list(on)].mean(axis=0)
        a = V[on[0]] - c
        a /= np.linalg.norm(a)
        b = np.cross(n, a)
        out.append(sorted(on, key=lambda t: math.atan2((V[t] - c) @ b, (V[t] - c) @ a)))
    return out


def edges(F):
    return sorted({tuple(sorted((f[i], f[(i + 1) % len(f)]))) for f in F for i in range(len(f))})


SCHLAFLI = {"tetrahedron": (3, 3), "cube": (4, 3), "octahedron": (3, 4), "dodecahedron": (5, 3),
            "icosahedron": (3, 5)}
COUNTS = {"tetrahedron": (4, 6, 4), "cube": (8, 12, 6), "octahedron": (6, 12, 8), "dodecahedron": (20, 30, 12),
          "icosahedron": (12, 30, 20)}

for _name in SCHLAFLI:
    _V = vertices(_name)
    _F = faces(_V)
    _E = edges(_F)
    assert (len(_V), len(_E), len(_F)) == COUNTS[_name], _name
    _p, _q = SCHLAFLI[_name]
    assert all(len(f) == _p for f in _F), _name
    assert all(sum(v in e for e in _E) == _q for v in range(len(_V))), _name
    _L = [np.linalg.norm(_V[a] - _V[b]) for a, b in _E]
    assert max(_L) - min(_L) < 1e-9, _name
    assert len(_V) - len(_E) + len(_F) == 2


def solid(name, radius=1.0):
    """The vertices scaled to the sphere of the given radius, the faces and the edges of a regular polyhedron."""
    V = vertices(name)
    V = radius * V / np.linalg.norm(V[0])
    F = faces(V)
    return V, F, edges(F)


def rotation(u, t):
    """The rotation by the angle t about the unit vector u, by the formula of Rodrigues."""
    u = np.asarray(u, float)
    u = u / np.linalg.norm(u)
    K = np.array([[0, -u[2], u[1]], [u[2], 0, -u[0]], [-u[1], u[0], 0]])
    return np.eye(3) + math.sin(t) * K + (1 - math.cos(t)) * K @ K


def _front_edges(V, F, e):
    shown = set()
    for f in F:
        P = V[f]
        if np.cross(P[1] - P[0], P[2] - P[0]) @ e > 1e-9:
            shown |= {tuple(sorted((f[i], f[(i + 1) % len(f)]))) for i in range(len(f))}
    return shown


def shade(c, V, F, view, fill="accent", k=0.82, opacity=0.8, edge="ink", width=0.7, hidden=True):
    """Draw the solid: the faces toward the eye filled and edged, and the other edges dashed and muted."""
    e = eye(view)
    for f in F:
        P = V[f]
        if np.cross(P[1] - P[0], P[2] - P[0]) @ e > 1e-9:
            c.polygon3(P, fill=fill, k=k, opacity=opacity, edge=edge, width=width)
    if hidden:
        shown = _front_edges(V, F, e)
        for i, j in edges(F):
            if (i, j) not in shown:
                c.segment3(V[i], V[j], color="muted", width=0.4, dash="dashed")


def wire(c, V, F, view, color="ink", width=0.5, hidden=True):
    """Draw only the edges of the solid: the edges of the faces toward the eye solid, the others dashed and muted."""
    shown = _front_edges(V, F, eye(view))
    for i, j in edges(F):
        if (i, j) in shown:
            c.segment3(V[i], V[j], color=color, width=width)
        elif hidden:
            c.segment3(V[i], V[j], color="muted", width=0.4, dash="dashed")


def spin(c, centre, axis, r, sweep, start=0.0, color="series2", width=0.8, label=None, pos="auto", gap=2.2):
    """A curved arrow in space: the arc of radius r about the axis through centre, from the angle start through the
    angle sweep (radians, counterclockwise seen from the tip of axis), with a tip at its end."""
    u = np.asarray(axis, float)
    u = u / np.linalg.norm(u)
    a = np.cross(u, (0.0, 0.0, 1.0) if abs(u[2]) < 0.9 else (1.0, 0.0, 0.0))
    a /= np.linalg.norm(a)
    b = np.cross(u, a)
    t = np.linspace(start, start + sweep, 48)
    P = np.asarray(centre, float) + r * (np.outer(np.cos(t), a) + np.outer(np.sin(t), b))
    for p, q in zip(P[:-2], P[1:-1]):
        c.segment3(p, q, color=color, width=width)
    c.segment3(P[-2], P[-1], color=color, width=width, arrow=True)
    if label:
        c.label(P[len(P) // 2], label, pos=pos, color=color, gap=gap)
