"""Helpers for the figures of S12 Chapter 12, pyramids, cones and spheres. It has no @figure, so it draws nothing by
itself, and its name does not start with _, so a change here draws again only the figures that import it.

The view is the parallel projection of Chapter 11 (the same azimuth AZ, elevation EL and colours), so the solids of
the two chapters look alike: a point p of space, with z up, goes to the page point (p . E1, p . E2).

    proj, D                     the page point of a point of space; the direction toward the reader
    ellipse, hull               the page points of a flat circle; the convex hull of page points
    poly_area                   the area of a flat polygon in space
    solid                       a convex solid with flat faces, from its corners and its faces
    prism, pyramid              a prism from a base and a slide; a pyramid from a base and an apex
    cylinder, cone              a cylinder or a cone on a flat circle (a cone with h < 0 stands on its point)
    sphere, hemisphere          a ball; a half ball on its flat face (dome) or hanging from it (bowl)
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
GLASS = (tint("accent", 0.93), tint("accent", 0.8), tint("accent", 0.88))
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


def proj(p, o=(0.0, 0.0)):
    """The page point of the point p of space, with the origin of space at the page point o."""
    p = np.asarray(p, dtype=float)
    return np.array([o[0] + p @ E1, o[1] + p @ E2])


def poly_area(pts) -> float:
    """The area of a flat polygon in space: half the length of the sum of the cross products."""
    p = [np.asarray(q, dtype=float) for q in pts]
    s = np.zeros(3)
    for i in range(len(p)):
        s += np.cross(p[i], p[(i + 1) % len(p)])
    return float(np.linalg.norm(s)) / 2


def key(q):
    return (round(float(q[0]), 9), round(float(q[1]), 9))


def hull(pts) -> list:
    """The convex hull of page points, counterclockwise (Andrew's monotone chain)."""
    p = sorted({key(q) for q in pts})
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


def solid(c, verts, faces, o=(0.0, 0.0), colors=ACCENT, width: float = LINE, hidden: bool = True):
    """Draw the convex solid with the corners verts (points of space) and the faces (lists of corner numbers). Only
    the faces turned toward the reader are filled; an edge between two hidden faces is dashed if hidden is True.
    Returns the page points of the corners."""
    vs = [np.asarray(q, dtype=float) for q in verts]
    centre = sum(vs) / len(vs)
    seen, normals = [], []
    for f in faces:
        q = [vs[i] for i in f]
        nn = np.cross(q[1] - q[0], q[2] - q[0])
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
    return page


def prism(c, base, shift, **kw):
    """Draw the prism with the base polygon `base` and the top base + shift. Returns the page points of the base
    and of the top."""
    b = [np.asarray(q, dtype=float) for q in base]
    n = len(b)
    vs = b + [q + np.asarray(shift, dtype=float) for q in b]
    faces = [list(range(n)), [n + i for i in range(n)]]
    faces += [[i, (i + 1) % n, n + (i + 1) % n, n + i] for i in range(n)]
    page = solid(c, vs, faces, **kw)
    return page[:n], page[n:]


def pyramid(c, base, apex, **kw):
    """Draw the pyramid with the base polygon `base` and the apex. Returns the page points of the base and of the
    apex."""
    n = len(base)
    vs = list(base) + [apex]
    faces = [list(range(n))] + [[i, (i + 1) % n, n] for i in range(n)]
    page = solid(c, vs, faces, **kw)
    return page[:n], page[n]


def ellipse(centre, r: float, o=(0.0, 0.0), n: int = 96) -> list:
    """The page points of the flat circle with the centre `centre` (a point of space) and the radius r."""
    cx, cy, cz = centre
    a = np.linspace(0, 2 * math.pi, n, endpoint=False)
    return [proj((cx + r * math.cos(t), cy + r * math.sin(t), cz), o) for t in a]


def dash_inside(c, ring, out):
    """Dash the runs of the closed list of page points `ring` that are not on the outline `out`."""
    on = {key(q) for q in out}
    m = len(ring)
    starts = [i for i in range(m) if key(ring[i]) in on]
    if not starts:
        c.path(ring, color="muted", width=HIDDEN, dash="dashed", closed=True)
        return
    run: list = []
    for k in range(m + 1):
        q = ring[(starts[0] + k) % m]
        if key(q) in on:
            if len(run) > 1:
                c.path(run + [q], color="muted", width=HIDDEN, dash="dashed")
            run = []
        else:
            if not run:
                run = [ring[(starts[0] + k - 1) % m]]
            run.append(q)


def cylinder(c, centre, r: float, h: float, shift=(0.0, 0.0), o=(0.0, 0.0), colors=ACCENT, width: float = LINE,
             hidden: bool = True, top: bool = True):
    """Draw a cylinder on the flat circle with the centre `centre` and the radius r; its top is the base moved up
    by h and sideways by shift. Returns the page points of the two ellipses."""
    cx, cy, cz = centre
    lo = ellipse(centre, r, o)
    hi = ellipse((cx + shift[0], cy + shift[1], cz + h), r, o)
    out = hull(lo + hi)
    c.polygon(out, fill=colors[2], width=width)
    if top:
        c.polygon(hi, fill=colors[1], width=width)
    if hidden:
        dash_inside(c, lo, out)
    return lo, hi


def cone(c, centre, r: float, h: float, shift=(0.0, 0.0), o=(0.0, 0.0), colors=ACCENT, width: float = LINE,
         hidden: bool = True):
    """Draw a cone on the flat circle with the centre `centre` and the radius r. The apex is the centre moved up by
    h and sideways by shift. With h > 0 the base is at the bottom and its back half is dashed; with h < 0 the cone
    stands on its point and the round top is filled. Returns the page points of the circle and of the apex."""
    cx, cy, cz = centre
    rim = ellipse(centre, r, o)
    apex = proj((cx + shift[0], cy + shift[1], cz + h), o)
    out = hull(rim + [apex])
    c.polygon(out, fill=colors[2], width=width)
    if h < 0:
        c.polygon(rim, fill=colors[1], width=width)
    elif hidden:
        dash_inside(c, rim, out)
    return rim, apex


def sphere(c, centre, r: float, o=(0.0, 0.0), colors=ACCENT, width: float = LINE, equator: bool = True):
    """Draw a ball with the centre `centre` and the radius r: its outline is a circle of radius r on the page. The
    equator has its front half solid and its back half dashed."""
    p = proj(centre, o)
    c.circle(p, r, fill=colors[2], color="ink", width=width)
    if equator:
        cx, cy, cz = centre
        a = np.linspace(0, 2 * math.pi, 97)
        pts = [np.array((cx + r * math.cos(t), cy + r * math.sin(t), cz)) for t in a]
        front = [proj(q, o) for q in pts if (q - np.asarray(centre, dtype=float)) @ D >= -1e-9]
        back = [proj(q, o) for q in pts if (q - np.asarray(centre, dtype=float)) @ D <= 1e-9]
        c.path(order_arc(front), color="ink", width=HIDDEN)
        c.path(order_arc(back), color="muted", width=HIDDEN, dash="dashed")
    return p


def order_arc(pts):
    """The page points of an arc of a circle in order, starting after the largest gap."""
    if len(pts) < 3:
        return pts
    gaps = [np.linalg.norm(pts[(i + 1) % len(pts)] - pts[i]) for i in range(len(pts))]
    i = int(np.argmax(gaps))
    return pts[i + 1:] + pts[:i + 1]


def hemisphere(c, centre, r: float, up: bool = True, o=(0.0, 0.0), colors=ACCENT, width: float = LINE,
               hidden: bool = True):
    """Draw a half ball whose flat face is the circle with the centre `centre` and the radius r. With up=True the
    dome is above the flat face (a dome on a floor; the back half of the rim is dashed); with up=False it hangs
    below (a bowl; the flat top is filled). Returns the page points of the rim."""
    cx, cy, cz = centre
    s = 1.0 if up else -1.0
    pts = []
    for t in np.linspace(0, 2 * math.pi, 72, endpoint=False):
        for f in np.linspace(0, math.pi / 2, 19):
            pts.append(proj((cx + r * math.cos(f) * math.cos(t), cy + r * math.cos(f) * math.sin(t),
                             cz + s * r * math.sin(f)), o))
    rim = ellipse(centre, r, o)
    out = hull(pts + rim)
    c.polygon(out, fill=colors[2], width=width)
    if not up:
        c.polygon(rim, fill=colors[1], width=width)
    elif hidden:
        dash_inside(c, rim, out)
    return rim


def dim(c, p, q, text: str, pos="auto", o=(0.0, 0.0), size: str = "", math: bool = False):
    """Write text at the middle of the edge from p to q (points of space)."""
    a, b = proj(p, o), proj(q, o)
    c.label((a + b) / 2, text, pos=pos, size=size, math=math)
