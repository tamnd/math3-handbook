"""Helpers for the figures of F1: regions of Venn diagrams, and arrow diagrams of functions and relations.

A figure program imports this file with

    import os, sys
    sys.path.insert(0, os.path.dirname(__file__))
    from _f1 import ...

Venn regions. A region is given by a pattern: one boolean for each circle, True for "inside". The boundary of a
bounded region is made of arcs of the circles. The program cuts each circle at its meeting points with the others,
tests the middle of each arc against the other circles, keeps the arcs whose middle has the membership of the
pattern, and chains them into closed loops. So a shaded region is exactly the set that the pattern describes, and
the program checks this on a grid of test points (`check_region`).

Arrow diagrams. A set is an oval with its elements as labelled dots in a column; an arrow goes from a dot of one
column to a dot of another. The arrows stop short of the dots, so that the heads do not hide them.
"""

from __future__ import annotations

import math

import numpy as np

from mhb.figlib import style
from mhb.figlib.tikz import FILL

TAU = 2 * math.pi


# ---------------------------------------------------------------------------------------------- Venn regions
def inside(circle, p) -> bool:
    (cx, cy), r = circle
    return (p[0] - cx) ** 2 + (p[1] - cy) ** 2 < r * r


def _meet_angles(ci, cj) -> list[float]:
    """The angles on circle ci of its meeting points with circle cj."""
    (x1, y1), r1 = ci
    (x2, y2), r2 = cj
    d = math.hypot(x2 - x1, y2 - y1)
    if d >= r1 + r2 or d <= abs(r1 - r2) or d == 0:
        return []
    a = (d * d + r1 * r1 - r2 * r2) / (2 * d)
    base = math.atan2(y2 - y1, x2 - x1)
    h = math.acos(max(-1.0, min(1.0, a / r1)))
    return [(base - h) % TAU, (base + h) % TAU]


def _arcs(circles, i):
    """The arcs of circle i between its meeting points: a list of (a0, a1) with a0 < a1, in radians."""
    cuts = sorted({round(t, 12) for j in range(len(circles)) if j != i for t in _meet_angles(circles[i], circles[j])})
    if not cuts:
        return [(0.0, TAU)]
    return [(cuts[k], cuts[k + 1] if k + 1 < len(cuts) else cuts[0] + TAU) for k in range(len(cuts))]


def _on(circle, t):
    (cx, cy), r = circle
    return np.array([cx + r * math.cos(t), cy + r * math.sin(t)])


def region_loops(circles, pattern, step_deg: float = 2.0) -> list[np.ndarray]:
    """The closed loops that bound the region of `pattern`. The region must lie inside at least one circle."""
    assert any(pattern), "the region outside all circles is not bounded: use the frame and fill_outside()"
    pieces = []
    for i, c in enumerate(circles):
        for a0, a1 in _arcs(circles, i):
            mid = _on(c, (a0 + a1) / 2)
            if all(inside(circles[j], mid) == pattern[j] for j in range(len(circles)) if j != i):
                n = max(3, int(math.degrees(a1 - a0) / step_deg))
                pts = np.array([_on(c, a0 + (a1 - a0) * k / n) for k in range(n + 1)])
                pieces.append(pts if pattern[i] else pts[::-1])
    loops = []
    while pieces:
        loop = [pieces.pop(0)]
        while np.linalg.norm(loop[-1][-1] - loop[0][0]) > 1e-6 and pieces:
            end = loop[-1][-1]
            k = min(range(len(pieces)), key=lambda q: np.linalg.norm(pieces[q][0] - end))
            assert np.linalg.norm(pieces[k][0] - end) < 1e-6, "the arcs of a Venn region do not chain"
            loop.append(pieces.pop(k))
        loops.append(np.vstack(loop))
    return loops


def region_center(circles, pattern, box, n: int = 120):
    """A point of the region far from its boundary (and from the frame `box`): the place for a label."""
    x0, x1, y0, y1 = box
    best, where = -1.0, None
    for x in np.linspace(x0, x1, n):
        for y in np.linspace(y0, y1, n):
            p = (x, y)
            if all(inside(c, p) == s for c, s in zip(circles, pattern)):
                d = min([abs(math.hypot(x - c[0][0], y - c[0][1]) - c[1]) for c in circles]
                        + [x - x0, x1 - x, y - y0, y1 - y])
                if d > best:
                    best, where = d, p
    assert where is not None, f"the region {pattern} is empty"
    return where


def check_region(circles, pattern, loops, box, n: int = 60):
    """Test that the loops bound the region of the pattern: a grid point is inside the loops (even-odd rule)
    exactly when its membership is the pattern. Points near a circle are left out."""
    paths = loops
    x0, x1, y0, y1 = box
    for x in np.linspace(x0, x1, n):
        for y in np.linspace(y0, y1, n):
            if min(abs(math.hypot(x - c[0][0], y - c[0][1]) - c[1]) for c in circles) < 0.03:
                continue
            want = all(inside(c, (x, y)) == s for c, s in zip(circles, pattern))
            got = sum(in_polygon(lp, (x, y)) for lp in paths) % 2 == 1
            assert want == got, f"region {pattern} wrong at {(x, y)}"


def in_polygon(poly, p) -> bool:
    """Ray casting: is the point p inside the closed polygon?"""
    x, y = p
    res = False
    n = len(poly)
    for k in range(n):
        (xa, ya), (xb, yb) = poly[k], poly[(k + 1) % n]
        if (ya > y) != (yb > y) and x < xa + (y - ya) * (xb - xa) / (yb - ya):
            res = not res
    return res


def shade(c, circles, pattern, k: float = 0.72, color: str = "accent"):
    """Fill the region of the pattern with a tint of the colour."""
    for lp in region_loops(circles, pattern):
        c.region(lp, color=color, k=k)


def fill_outside(c, circles, box, k: float = 0.72, color: str = "accent"):
    """Fill the part of the frame outside all circles: the frame in the tint, then the union in white."""
    x0, x1, y0, y1 = box
    c.region([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color=color, k=k)
    m = len(circles)
    for bits in range(1, 2 ** m):
        pat = tuple(bool(bits >> j & 1) for j in range(m))
        for lp in region_loops(circles, pat):
            c.path(lp, color=None, closed=True, fill="white", layer=FILL)


def outlines(c, circles, box=None, names=(), name_at=(), width: float = style.VECTOR):
    """The circles in ink, the frame of the universe in grey, and the names of the sets."""
    if box is not None:
        x0, x1, y0, y1 = box
        c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color="muted", width=style.CONSTR)
    for (ctr, r) in circles:
        c.circle(ctr, r, color="ink", width=width)
    for nm, at in zip(names, name_at):
        c.label(at, nm, pos="center")


# ---------------------------------------------------------------------------------------------- arrow diagrams
def column(x: float, n: int, gap: float = 0.55, y0: float = 0.0):
    """The places of n dots in a column at x, centred on y0, from the top down."""
    top = y0 + gap * (n - 1) / 2
    return [(x, top - gap * k) for k in range(n)]


def oval(c, x: float, ys, rx: float = 0.42, pad: float = 0.36, name: str | None = None, fill: bool = True,
         k: float = 0.9, name_pos: str = "above"):
    """An upright oval round the dots of a column at x, with the name of the set above it."""
    lo, hi = min(ys) - pad, max(ys) + pad
    cy, ry = (lo + hi) / 2, (hi - lo) / 2
    t = np.linspace(0, TAU, 120, endpoint=False)
    pts = np.stack([x + rx * np.cos(t), cy + ry * np.sin(t)], axis=1)
    if fill:
        c.region(pts, color="muted", k=k)
    c.path(pts, color="muted", width=style.CTRL, closed=True)
    if name:
        c.label((x, hi + 0.08) if name_pos == "above" else (x, lo - 0.08), name, pos=name_pos)
    return (cy, ry)


def dots(c, pts, labels, side: str = "left", color="ink"):
    for p, lab in zip(pts, labels):
        c.point(p, color=color, r=1.6)
        if lab is not None and lab != "":
            c.label(p, lab, pos=side, gap=3.2, color=color)


def link(c, p, q, color="ink", width: float = style.VECTOR, shrink: float = 0.09, bend: float = 0.0, dash="solid"):
    """An arrow from the dot p to the dot q that stops short of both dots; bend > 0 bows it to the left."""
    p, q = np.asarray(p, float), np.asarray(q, float)
    d = q - p
    L = float(np.linalg.norm(d))
    u = d / L
    a, b = p + shrink * u, q - shrink * u
    if bend == 0.0:
        c.arrow(a, b, color=color, width=width, dash=dash)
        return
    nrm = np.array([-u[1], u[0]])
    mid = (a + b) / 2 + bend * L * nrm
    ts = np.linspace(0, 1, 30)
    pts = [(1 - t) ** 2 * a + 2 * (1 - t) * t * mid + t * t * b for t in ts]
    c.path(pts, color=color, width=width, dash=dash, arrow="->")


def loop_arrow(c, p, color="ink", width: float = style.VECTOR, r: float = 0.17, toward: float = 90.0):
    """A small loop at the dot p, for a pair (a, a) of a relation; `toward` is the direction of the loop."""
    p = np.asarray(p, float)
    th = math.radians(toward)
    ctr = p + r * np.array([math.cos(th), math.sin(th)])
    a0 = th + math.pi + 0.9
    a1 = th + math.pi - 0.9 + TAU
    ts = np.linspace(a0, a1, 40)
    pts = [ctr + r * np.array([math.cos(t), math.sin(t)]) for t in ts]
    c.path(pts, color=color, width=width, arrow="->")


def mapping(c, A, B, pairs, xa: float = 0.0, xb: float = 2.0, gap: float = 0.5, names=("A", "B"), color="ink",
            ovals: bool = True, ya: float = 0.0, yb: float = 0.0):
    """An arrow diagram: the elements of A in a column at xa, those of B in a column at xb, and an arrow for each
    pair (a, b). Returns the places of the dots of A and of B, as dictionaries."""
    pa = dict(zip(A, column(xa, len(A), gap, ya)))
    pb = dict(zip(B, column(xb, len(B), gap, yb)))
    if ovals:
        oval(c, xa, [p[1] for p in pa.values()], name=names[0])
        oval(c, xb, [p[1] for p in pb.values()], name=names[1])
    dots(c, list(pa.values()), [str(a) for a in A], side="left")
    dots(c, list(pb.values()), [str(b) for b in B], side="right")
    for a, b in pairs:
        link(c, pa[a], pb[b], color=color)
    return pa, pb


def is_function(A, B, pairs) -> bool:
    """Each element of A has exactly one arrow, and each arrow ends in B."""
    return all(sum(1 for x, _ in pairs if x == a) == 1 for a in A) and all(y in B for _, y in pairs)
