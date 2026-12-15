"""Helpers for the figures of S12 Chapter 11, prisms and cylinders. It has no @figure, so it draws nothing by itself,
and its name does not start with _, so a change here draws again only the figures that import it.

The view is a parallel projection from the direction with the azimuth AZ and the elevation EL (in degrees): a point
p of space, with z up, goes to the page point (p . E1, p . E2). A circle that lies flat (z constant) becomes an
ellipse with a horizontal long axis, so the ends of an upright cylinder look as in a photograph.

    proj, D                     the page point of a point of space; the direction toward the reader
    prism                       a prism from its base polygon (points of space) and the slide from the base to the top
    cylinder                    a cylinder from the centre of its base, its radius, its height and a sideways slide
    ellipse                     the page points of a flat circle
    hull                        the convex hull of page points (the outline of a solid)
    area2, poly_area            the area of a polygon in the plane; the area of a flat polygon in space
    dim                         a length written at the middle of an edge

Look: faces in light tints of the accent (tops darker, right faces between), outlines in ink, hidden edges muted and
dashed, a cross-section in a strong tint of the accent.
"""

from __future__ import annotations

import math

import numpy as np

from mhb.figlib import tint

AZ, EL = -62.0, 22.0
FRONT = tint("accent", 0.86)
TOP = tint("accent", 0.62)
SIDE = tint("accent", 0.74)
CUT = tint("accent", 0.45)
PALE = tint("muted", 0.88)
PALE_TOP = tint("muted", 0.72)
PALE_SIDE = tint("muted", 0.8)
ACCENT = (FRONT, TOP, SIDE)
GREY = (PALE, PALE_TOP, PALE_SIDE)
LINE = 0.8
HIDDEN = 0.5


def axes(az: float = AZ, el: float = EL):
    """The page directions E1 (right) and E2 (up), and the direction D toward the reader, for a view."""
    a, e = math.radians(az), math.radians(el)
    e1 = np.array([-math.sin(a), math.cos(a), 0.0])
    e2 = np.array([-math.sin(e) * math.cos(a), -math.sin(e) * math.sin(a), math.cos(e)])
    d = np.array([math.cos(e) * math.cos(a), math.cos(e) * math.sin(a), math.sin(e)])
    return e1, e2, d


E1, E2, D = axes()


def proj(p, o=(0.0, 0.0), az: float = AZ, el: float = EL):
    """The page point of the point p of space, with the origin of space at the page point o."""
    e1, e2, _ = axes(az, el) if (az, el) != (AZ, EL) else (E1, E2, D)
    p = np.asarray(p, dtype=float)
    return np.array([o[0] + p @ e1, o[1] + p @ e2])


def area2(pts) -> float:
    """The area of a polygon in the plane (shoelace formula), positive when the corners go counterclockwise."""
    s = 0.0
    for i in range(len(pts)):
        x0, y0 = pts[i]
        x1, y1 = pts[(i + 1) % len(pts)]
        s += x0 * y1 - x1 * y0
    return s / 2


def poly_area(pts) -> float:
    """The area of a flat polygon in space: half the length of the sum of the cross products."""
    p = [np.asarray(q, dtype=float) for q in pts]
    s = np.zeros(3)
    for i in range(len(p)):
        s += np.cross(p[i], p[(i + 1) % len(p)])
    return float(np.linalg.norm(s)) / 2


def hull(pts) -> list:
    """The convex hull of page points, counterclockwise (Andrew's monotone chain)."""
    p = sorted({(round(float(x), 9), round(float(y), 9)) for x, y in pts})
    if len(p) < 3:
        return p

    def turn(o, a, b):
        return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])

    lo, hi = [], []
    for q in p:
        while len(lo) >= 2 and turn(lo[-2], lo[-1], q) <= 1e-12:
            lo.pop()
        lo.append(q)
    for q in reversed(p):
        while len(hi) >= 2 and turn(hi[-2], hi[-1], q) <= 1e-12:
            hi.pop()
        hi.append(q)
    return lo[:-1] + hi[:-1]


def shade(n, colors):
    """The colour of a face with the outward normal n: a top face, a face to the right, or a face to the front."""
    if n[2] > 0.5:
        return colors[1]
    return colors[2] if n @ E1 > 0.05 else colors[0]


def prism(c, base, shift, o=(0.0, 0.0), colors=ACCENT, width: float = LINE, hidden: bool = True):
    """Draw the prism with the base polygon `base` (points of space in one plane) and the top base + shift. Only the
    faces turned toward the reader are filled; the edges between two hidden faces are dashed if hidden is True.
    Returns the page points of the base and of the top."""
    b = [np.asarray(q, dtype=float) for q in base]
    s = np.asarray(shift, dtype=float)
    t = [q + s for q in b]
    n = len(b)
    centre = (sum(b) + sum(t)) / (2 * n)
    faces = [list(range(n)), [n + i for i in range(n)]]
    faces += [[i, (i + 1) % n, n + (i + 1) % n, n + i] for i in range(n)]
    vs = b + t
    seen, normals = [], []
    for f in faces:
        q = [vs[i] for i in f]
        nn = np.cross(q[1] - q[0], q[2] - q[0])
        if np.linalg.norm(nn) < 1e-12:
            nn = np.cross(q[2] - q[0], q[3] - q[0])
        nn = nn / np.linalg.norm(nn)
        if nn @ (sum(q) / len(q) - centre) < 0:
            nn = -nn
        normals.append(nn)
        seen.append(nn @ D > 1e-9)
    page = [proj(v, o) for v in vs]
    for f, nn, ok in zip(faces, normals, seen):
        if ok:
            c.polygon([page[i] for i in f], fill=shade(nn, colors), width=width)
    if hidden:
        edges: dict = {}
        for k, f in enumerate(faces):
            for i in range(len(f)):
                e = tuple(sorted((f[i], f[(i + 1) % len(f)])))
                edges.setdefault(e, []).append(k)
        for (i, j), fs in edges.items():
            if not any(seen[k] for k in fs):
                c.segment(page[i], page[j], color="muted", width=HIDDEN, dash="dashed")
    return page[:n], page[n:]


def ellipse(centre, r: float, o=(0.0, 0.0), n: int = 96) -> list:
    """The page points of the flat circle with the centre `centre` (a point of space) and the radius r."""
    cx, cy, cz = centre
    a = np.linspace(0, 2 * math.pi, n, endpoint=False)
    return [proj((cx + r * math.cos(t), cy + r * math.sin(t), cz), o) for t in a]


def cylinder(c, centre, r: float, h: float, shift=(0.0, 0.0), o=(0.0, 0.0), colors=ACCENT, width: float = LINE,
             hidden: bool = True, top: bool = True):
    """Draw a cylinder whose base is the flat circle with the centre `centre` and the radius r, and whose top is the
    base moved up by h and sideways by shift = (dx, dy). The outline is the hull of the two ellipses. The part of the
    base that the solid hides is dashed. Returns the page points of the two ellipses."""
    cx, cy, cz = centre
    lo = ellipse(centre, r, o)
    hi = ellipse((cx + shift[0], cy + shift[1], cz + h), r, o)
    out = hull(lo + hi)
    c.polygon(out, fill=colors[2], width=width)
    if top:
        c.polygon(hi, fill=colors[1], width=width)
    on = {(round(float(x), 9), round(float(y), 9)) for x, y in out}
    if hidden:
        run: list = []
        m = len(lo)
        start = next(i for i in range(m) if (round(float(lo[i][0]), 9), round(float(lo[i][1]), 9)) in on)
        for k in range(m + 1):
            q = lo[(start + k) % m]
            if (round(float(q[0]), 9), round(float(q[1]), 9)) in on:
                if len(run) > 1:
                    c.path(run + [q], color="muted", width=HIDDEN, dash="dashed")
                run = []
            else:
                if not run:
                    run = [lo[(start + k - 1) % m]]
                run.append(q)
    return lo, hi


def dim(c, p, q, text: str, pos="auto", o=(0.0, 0.0), size: str = "", math: bool = False):
    """Write text at the middle of the edge from p to q (points of space)."""
    a, b = proj(p, o), proj(q, o)
    c.label((a + b) / 2, text, pos=pos, size=size, math=math)
