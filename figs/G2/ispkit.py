"""Shared drawing for the figures of G2, Chapter 3 (no figure here): the five regular polyhedra with exact
coordinates, their faces found from the vertices, and a drawing of a solid with its hidden edges dashed.

The faces come from the vertices: a face is a plane through three vertices with all the vertices on one side.
So a drawing cannot disagree with the coordinates in the text.
"""

import itertools
import math

import numpy as np

PHI = (1 + math.sqrt(5)) / 2


def eye(view):
    """The unit vector from the target toward the eye of the camera with view = (azimuth, elevation)."""
    a, e = math.radians(view[0]), math.radians(view[1])
    return np.array([math.cos(e) * math.cos(a), math.cos(e) * math.sin(a), math.sin(e)])


def cyc(p):
    """The three cyclic shifts of the coordinates of p."""
    x, y, z = p
    return [(x, y, z), (z, x, y), (y, z, x)]


def signs(p):
    """All the points got from p by changing the signs of its nonzero coordinates."""
    out = set()
    for s in itertools.product((1, -1), repeat=3):
        out.add(tuple(si * pi if pi != 0 else 0.0 for si, pi in zip(s, p)))
    return sorted(out)


def vertices(name):
    if name == "tetrahedron":
        V = [(1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1)]
    elif name == "cube":
        V = signs((1, 1, 1))
    elif name == "octahedron":
        V = [q for p in cyc((1, 0, 0)) for q in signs(p)]
    elif name == "icosahedron":
        V = [q for p in cyc((0, 1, PHI)) for q in signs(p)]
    elif name == "dodecahedron":
        V = signs((1, 1, 1)) + [q for p in cyc((0, PHI, 1 / PHI)) for q in signs(p)]
    else:
        raise ValueError(name)
    return np.array(V, float)


def faces(V, tol=1e-9):
    """The faces of the convex hull of the points V, each a list of indices in counterclockwise order seen from
    outside."""
    out, seen = [], set()
    for i, j, k in itertools.combinations(range(len(V)), 3):
        n = np.cross(V[j] - V[i], V[k] - V[i])
        if np.linalg.norm(n) < tol:
            continue
        n /= np.linalg.norm(n)
        d = V @ n - V[i] @ n
        if (d > tol).any() and (d < -tol).any():
            continue
        if (d > tol).any():
            n = -n
        on = tuple(sorted(np.flatnonzero(abs(d) < tol)))
        if on in seen:
            continue
        seen.add(on)
        c = V[list(on)].mean(axis=0)
        a = V[on[0]] - c
        a /= np.linalg.norm(a)
        b = np.cross(n, a)
        on = sorted(on, key=lambda t: math.atan2((V[t] - c) @ b, (V[t] - c) @ a))
        out.append(list(on))
    return out


def edges(F):
    return sorted({tuple(sorted((f[i], f[(i + 1) % len(f)]))) for f in F for i in range(len(f))})


def solid(name):
    """The vertices scaled to the unit sphere, the faces and the edges of a regular polyhedron."""
    V = vertices(name)
    V = V / np.linalg.norm(V[0])
    F = faces(V)
    return V, F, edges(F)


def shade(c, V, F, view, fill="accent", k=0.82, opacity=0.8, edge="ink", width=0.7, hidden=True):
    """Draw the solid: the faces toward the eye filled and edged, and the other edges dashed and muted."""
    e = eye(view)
    front = []
    for f in F:
        P = V[f]
        n = np.cross(P[1] - P[0], P[2] - P[0])
        front.append(n @ e > 1e-9)
    shown = set()
    for f, fr in zip(F, front):
        if fr:
            c.polygon3(V[f], fill=fill, k=k, opacity=opacity, edge=edge, width=width)
            shown |= {tuple(sorted((f[i], f[(i + 1) % len(f)]))) for i in range(len(f))}
    if hidden:
        for i, j in edges(F):
            if (i, j) not in shown:
                c.segment3(V[i], V[j], color="muted", width=0.4, dash="dashed")


def wire(c, V, F, view, color="ink", width=0.5):
    """Draw only the edges of the solid: the edges of the faces toward the eye solid, the others dashed and muted."""
    e = eye(view)
    shown = set()
    for f in F:
        P = V[f]
        if np.cross(P[1] - P[0], P[2] - P[0]) @ e > 1e-9:
            shown |= {tuple(sorted((f[i], f[(i + 1) % len(f)]))) for i in range(len(f))}
    for i, j in edges(F):
        if (i, j) in shown:
            c.segment3(V[i], V[j], color=color, width=width)
        else:
            c.segment3(V[i], V[j], color="muted", width=0.4, dash="dashed")
