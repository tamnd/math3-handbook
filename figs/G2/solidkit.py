"""Shared data for the figures of G2, Chapter 3 (no figure here): the five Platonic solids from the coordinates of
Section 3.3, their faces, and the drawing of a convex solid seen from a camera.

The faces are computed from the vertices: a face is the set of vertices on which a linear function takes its
largest value, when that set has at least three points. The module checks the counts V, E, F and the Schläfli
symbol of each solid, so a figure cannot draw a solid that disagrees with the text.
"""

import itertools
import math

import numpy as np

PHI = (1 + math.sqrt(5)) / 2


def _cyclic(v):
    x, y, z = v
    return [(x, y, z), (z, x, y), (y, z, x)]


def _signs(v):
    out = set()
    for s in itertools.product((1, -1), repeat=3):
        out.add(tuple(a * b for a, b in zip(s, v)))
    return out


def vertices(name):
    """The vertices of the solid in the coordinates of the text."""
    if name == "tetrahedron":
        pts = [(1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1)]
    elif name == "cube":
        pts = list(itertools.product((1, -1), repeat=3))
    elif name == "octahedron":
        pts = [(1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)]
    elif name == "icosahedron":
        pts = sorted({c for s in _signs((0, 1, PHI)) for c in _cyclic(s)})
    elif name == "dodecahedron":
        pts = list(itertools.product((1, -1), repeat=3))
        pts += sorted({c for s in _signs((0, PHI, 1 / PHI)) for c in _cyclic(s)})
    else:
        raise ValueError(name)
    return np.array(pts, float)


def faces(V):
    """The faces of the convex hull of V, each as a list of vertex indices in cyclic order, with the outer normal."""
    out = {}
    for i, j, k in itertools.combinations(range(len(V)), 3):
        n = np.cross(V[j] - V[i], V[k] - V[i])
        if np.linalg.norm(n) < 1e-9:
            continue
        n = n / np.linalg.norm(n)
        d = V @ n - V[i] @ n
        if d.max() > 1e-9 and d.min() < -1e-9:
            continue
        if d.max() > 1e-9:
            n, d = -n, -d
        idx = tuple(sorted(int(t) for t in np.nonzero(np.abs(d) < 1e-9)[0]))
        out[idx] = n
    res = []
    for idx, n in out.items():
        c = V[list(idx)].mean(axis=0)
        a = V[idx[0]] - c
        a /= np.linalg.norm(a)
        b = np.cross(n, a)
        order = sorted(idx, key=lambda t: math.atan2((V[t] - c) @ b, (V[t] - c) @ a))
        res.append((order, n))
    return res


def edges(F):
    E = set()
    for f, _ in F:
        for a, b in zip(f, f[1:] + f[:1]):
            E.add((min(a, b), max(a, b)))
    return sorted(E)


SCHLAFLI = {"tetrahedron": (3, 3), "cube": (4, 3), "octahedron": (3, 4), "icosahedron": (3, 5),
            "dodecahedron": (5, 3)}
COUNTS = {"tetrahedron": (4, 6, 4), "cube": (8, 12, 6), "octahedron": (6, 12, 8), "icosahedron": (12, 30, 20),
          "dodecahedron": (20, 30, 12)}

SOLIDS = {}
for _name in SCHLAFLI:
    _V = vertices(_name)
    _F = faces(_V)
    _E = edges(_F)
    assert (len(_V), len(_E), len(_F)) == COUNTS[_name], _name
    _p, _q = SCHLAFLI[_name]
    assert all(len(f) == _p for f, _ in _F), _name
    assert all(sum(v in e for e in _E) == _q for v in range(len(_V))), _name
    _L = [np.linalg.norm(_V[a] - _V[b]) for a, b in _E]
    assert max(_L) - min(_L) < 1e-9, _name
    assert len(_V) - len(_E) + len(_F) == 2
    SOLIDS[_name] = (_V, _F, _E)


def rotation(u, t):
    """The rotation by the angle t about the unit vector u, by the formula of Rodrigues."""
    u = np.asarray(u, float)
    u = u / np.linalg.norm(u)
    K = np.array([[0, -u[2], u[1]], [u[2], 0, -u[0]], [-u[1], u[0], 0]])
    return np.eye(3) + math.sin(t) * K + (1 - math.cos(t)) * K @ K


def draw_solid(c, V, F, E, eye, fill="accent", k=0.86, hidden=True, edge="ink", width=0.8, shade=True):
    """Draw a convex solid on the canvas c: hidden edges dashed and grey, visible faces tinted, visible edges in ink.
    eye is the unit vector toward the viewer (the camera's eye)."""
    vis = [n @ eye > 1e-9 for _, n in F]
    front = set()
    for (f, n), v in zip(F, vis):
        if v:
            for a, b in zip(f, f[1:] + f[:1]):
                front.add((min(a, b), max(a, b)))
    if hidden:
        for a, b in E:
            if (a, b) not in front:
                c.segment(V[a], V[b], color="muted", width=0.4, dash="dashed")
    for (f, n), v in zip(F, vis):
        if v:
            kk = k + (0.08 * (1 - n @ eye) if shade else 0)
            c.region([V[t] for t in f], color=fill, k=min(kk, 0.97))
    for a, b in sorted(front):
        c.segment(V[a], V[b], color=edge, width=width)
