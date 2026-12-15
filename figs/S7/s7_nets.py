"""Helpers for the figures of S7, Chapter 11 (unfolding a box: nets and surface area). It has no @figure, so it
draws nothing by itself, and its name does not start with "_", so only the figures of Chapter 11 that import it
depend on it.

proj() is the slanted view of a point (x, y, z): x goes right, y goes up, z goes back at 35 degrees, at half size.
solid() draws a convex solid from its corners and faces: the faces that look at the reader are filled, the edges
behind the solid are dashed. box() and prism() and pyramid() give corners and faces for solid(). rolls() rolls a
cube over a pattern of squares and says which face of the cube lies on each square, so a program can test that a
pattern folds into a cube. free() is the shape of a pattern up to turning and flipping, and hexominoes() lists all
35 patterns of six squares.

Look: outlines in ink, fills in tints of the accent, hidden edges dashed, so the picture reads in grey.
"""

from __future__ import annotations

import math

from mhb.figlib import tint
from mhb.figlib import school as sk

LINE = 0.9
THIN = 0.5
SHADE = tint("accent", 0.5)
MID = tint("accent", 0.7)
LIGHT = tint("accent", 0.85)
PALE = tint("muted", 0.88)
ANG = math.radians(35)
K = 0.5
# the direction that the slanted view squashes to a point; a face is seen when its outward normal n has n.V < 0
V = (-K * math.cos(ANG), -K * math.sin(ANG), 1.0)


def kid(c, size: str = "normalsize"):
    return sk.kid(c, size)


def close(a, b, eps=1e-9):
    return abs(a - b) < eps


def proj(p, at=(0.0, 0.0)):
    x, y, z = p
    return (at[0] + x + K * z * math.cos(ANG), at[1] + y + K * z * math.sin(ANG))


def sub(a, b):
    return tuple(x - y for x, y in zip(a, b))


def cross(a, b):
    return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def normal(pts, centre):
    """The normal of the flat face pts that points away from the centre of the solid."""
    n = cross(sub(pts[1], pts[0]), sub(pts[2], pts[0]))
    if dot(n, sub(pts[0], centre)) < 0:
        n = tuple(-t for t in n)
    return n


def edges_of(faces):
    es = {}
    for k, f in enumerate(faces):
        for i in range(len(f)):
            e = tuple(sorted((f[i], f[(i + 1) % len(f)])))
            es.setdefault(e, []).append(k)
    return es


def counts(verts, faces):
    """Faces, vertices and edges of a solid; every edge must touch exactly two faces."""
    es = edges_of(faces)
    assert all(len(v) == 2 for v in es.values())
    return len(faces), len(verts), len(es)


def solid(c, verts, faces, at=(0.0, 0.0), fills=None, width=LINE, hidden=True, normals=None):
    """Draw a solid. fills is one fill for each face, or None for the default tint. The outward normals are found
    from the centre, which is right for a convex solid; give normals for a solid that is not convex."""
    cen = tuple(sum(v[i] for v in verts) / len(verts) for i in range(3))
    seen = []
    for k, f in enumerate(faces):
        pts = [verts[i] for i in f]
        n = normals[k] if normals else normal(pts, cen)
        seen.append(dot(n, V) < -1e-9)
    for k, f in enumerate(faces):
        if seen[k]:
            fill = fills[k] if fills else LIGHT
            c.polygon([proj(verts[i], at) for i in f], fill=fill, color=None)
    for (i, j), fs in edges_of(faces).items():
        vis = any(seen[k] for k in fs)
        if vis:
            c.segment(proj(verts[i], at), proj(verts[j], at), width=width)
        elif hidden:
            c.segment(proj(verts[i], at), proj(verts[j], at), width=THIN, dash="dashed")
    return seen


def box(l, h, w):
    """A box l long (x), h high (y) and w deep (z)."""
    verts = [(x, y, z) for z in (0, w) for y in (0, h) for x in (0, l)]
    # index = x + 2y + 4z with 0/1 values
    faces = [[0, 1, 3, 2], [4, 6, 7, 5], [0, 4, 5, 1], [2, 3, 7, 6], [0, 2, 6, 4], [1, 5, 7, 3]]
    return verts, faces


def prism(base, depth):
    """A prism whose two ends are the polygon base (in the xy plane, counterclockwise), depth deep."""
    n = len(base)
    verts = [(x, y, 0.0) for x, y in base] + [(x, y, depth) for x, y in base]
    faces = [list(range(n)), list(range(n, 2 * n))]
    faces += [[i, (i + 1) % n, n + (i + 1) % n, n + i] for i in range(n)]
    return verts, faces


def prism_normals(base):
    """Outward normals of prism(base, depth) for a counterclockwise base, convex or not."""
    n = len(base)
    out = [(0.0, 0.0, -1.0), (0.0, 0.0, 1.0)]
    for i in range(n):
        (x0, y0), (x1, y1) = base[i], base[(i + 1) % n]
        out.append((y1 - y0, x0 - x1, 0.0))
    return out


def unit_grid(c, l, h, w, at=(0.0, 0.0), width=THIN):
    """Lines of the unit cubes on the three faces of the box l x h x w that the reader sees: front, top, right."""
    for i in range(1, l):
        c.segment(proj((i, 0, 0), at), proj((i, h, 0), at), width=width)
        c.segment(proj((i, h, 0), at), proj((i, h, w), at), width=width)
    for j in range(1, h):
        c.segment(proj((0, j, 0), at), proj((l, j, 0), at), width=width)
        c.segment(proj((l, j, 0), at), proj((l, j, w), at), width=width)
    for k in range(1, w):
        c.segment(proj((0, h, k), at), proj((l, h, k), at), width=width)
        c.segment(proj((l, 0, k), at), proj((l, h, k), at), width=width)


def outside(cubes):
    """The number of unit squares on the outside of a solid made of unit cubes (a set of (x, y, z))."""
    cubes = set(cubes)
    nb = ((1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1))
    return sum(1 for (x, y, z) in cubes for d in nb if (x + d[0], y + d[1], z + d[2]) not in cubes)


def runs(cells):
    """The lengths of the rows of squares, left to right, in a pattern."""
    cells = set(cells)
    out = []
    for x, y in cells:
        if (x - 1, y) not in cells:
            k = 0
            while (x + k, y) in cells:
                k += 1
            out.append(k)
    return sorted(out, reverse=True)


def pyramid(base, apex):
    """A pyramid on the polygon base (points (x, z) on the ground, y = 0) with its apex at the point apex."""
    n = len(base)
    verts = [(x, 0.0, z) for x, z in base] + [apex]
    faces = [list(range(n))] + [[i, (i + 1) % n, n] for i in range(n)]
    return verts, faces


def square(c, x, y, s=1.0, fill=LIGHT, width=LINE, text=None, size="normalsize"):
    c.polygon([(x, y), (x + s, y), (x + s, y + s), (x, y + s)], fill=fill, width=width)
    if text is not None:
        c.text((x + s / 2, y + s / 2), text, size=size)


def rolls(cells):
    """Roll a cube from the first square over the pattern. Return the face of the cube (as a direction) that lies on
    each square. The pattern folds into a cube exactly when there are 6 squares and 6 different faces."""
    cells = [tuple(p) for p in cells]
    start = cells[0]
    seen = {start: (0, 0, -1)}
    stack = [(start, ((0, 0, -1), (0, 1, 0), (1, 0, 0)))]

    def neg(v):
        return tuple(-t for t in v)

    while stack:
        (x, y), (d, n, e) = stack.pop()
        moves = {(1, 0): (e, n, neg(d)), (-1, 0): (neg(e), n, d), (0, 1): (n, neg(d), e), (0, -1): (neg(n), d, e)}
        for (mx, my), frame in moves.items():
            q = (x + mx, y + my)
            if q in cells and q not in seen:
                seen[q] = frame[0]
                stack.append((q, frame))
    return seen


def folds(cells):
    got = rolls(cells)
    return len(cells) == 6 and len(got) == 6 and len(set(got.values())) == 6


def opposite(cells, a, b):
    """True when the squares a and b of a cube pattern land on opposite faces."""
    got = rolls(cells)
    return got[tuple(a)] == tuple(-t for t in got[tuple(b)])


def norm(cells):
    mx = min(x for x, y in cells)
    my = min(y for x, y in cells)
    return tuple(sorted((x - mx, y - my) for x, y in cells))


def free(cells):
    """The shape of a pattern, the same for all its turns and flips."""
    forms = []
    pts = list(cells)
    for _ in range(4):
        pts = [(-y, x) for x, y in pts]
        forms.append(norm(pts))
        forms.append(norm([(-x, y) for x, y in pts]))
    return min(forms)


def hexominoes():
    """All the patterns of six squares joined edge to edge, one for each shape: there are 35."""
    shapes = {free([(0, 0)])}
    for _ in range(5):
        nxt = set()
        for s in shapes:
            for x, y in s:
                for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    q = (x + dx, y + dy)
                    if q not in s:
                        nxt.add(free(list(s) + [q]))
        shapes = nxt
    return sorted(shapes)


def dim(c, p, q, text, pos, size="normalsize"):
    """Write `text` at the middle of the segment pq, on the side `pos`."""
    c.text(((p[0] + q[0]) / 2, (p[1] + q[1]) / 2), text, pos=pos, size=size)
