"""Helpers for the figures of A1 Chapter 2: clipping lines and planes to a box, a projection
for pictures in space, and TikZ snippets. Files whose names start with _ are not figures."""

from __future__ import annotations

import math
from fractions import Fraction


def f(v: float) -> str:
    """A number for TikZ, with at most three decimals."""
    s = f"{float(v):.3f}".rstrip("0").rstrip(".")
    return "0" if s in ("-0", "") else s


def pt(p) -> str:
    return f"({f(p[0])},{f(p[1])})"


def clip_line(a, b, c, x0, x1, y0, y1):
    """The segment of the line a x + b y = c inside the box [x0, x1] x [y0, y1]."""
    pts = []
    if b != 0:
        for x in (x0, x1):
            y = (c - a * x) / b
            if y0 - 1e-9 <= y <= y1 + 1e-9:
                pts.append((x, y))
    if a != 0:
        for y in (y0, y1):
            x = (c - b * y) / a
            if x0 - 1e-9 <= x <= x1 + 1e-9:
                pts.append((x, y))
    pts = sorted(set((round(x, 9), round(y, 9)) for x, y in pts))
    return pts[0], pts[-1]


def grid2d(x0, x1, y0, y1, label_x="x", label_y="y", ticks=True, step=1) -> list[str]:
    """A light grid with axes and integer ticks."""
    out = [f"\\draw[muted!25, line width=0.4pt] ({x0},{y0}) grid[step={step}] ({x1},{y1});",
           f"\\draw[muted, line width=0.4pt, -{{Stealth[length=4pt]}}] ({x0},0) -- ({f(x1 + 0.5)},0) node[right, ink] {{${label_x}$}};",
           f"\\draw[muted, line width=0.4pt, -{{Stealth[length=4pt]}}] (0,{y0}) -- (0,{f(y1 + 0.5)}) node[above, ink] {{${label_y}$}};"]
    if ticks:
        for x in range(math.ceil(x0), math.floor(x1) + 1):
            if x != 0 and x % step == 0:
                out.append(f"\\node[muted, font=\\scriptsize, below] at ({x},0) {{${x}$}};")
        for y in range(math.ceil(y0), math.floor(y1) + 1):
            if y != 0 and y % step == 0:
                out.append(f"\\node[muted, font=\\scriptsize, left] at (0,{y}) {{${y}$}};")
    return out


# Pictures in space: an orthographic view with the z axis up.

class View:
    def __init__(self, azimuth=35.0, elevation=22.0, scale=1.0):
        self.a = math.radians(azimuth)
        self.e = math.radians(elevation)
        self.s = scale

    def __call__(self, p):
        x, y, z = (float(t) for t in p)
        ca, sa, ce, se = math.cos(self.a), math.sin(self.a), math.cos(self.e), math.sin(self.e)
        X = y * ca - x * sa
        Y = z * ce - (x * ca + y * sa) * se
        return (self.s * X, self.s * Y)

    def depth(self, p):
        """Larger is nearer to the eye."""
        x, y, z = (float(t) for t in p)
        ca, sa, ce, se = math.cos(self.a), math.sin(self.a), math.cos(self.e), math.sin(self.e)
        return (x * ca + y * sa) * ce + z * se


def cross(u, v):
    return (u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0])


def dot(u, v):
    return sum(a * b for a, b in zip(u, v))


def add(u, v, t=1.0):
    return tuple(a + t * b for a, b in zip(u, v))


def plane_in_box(n, d, lo, hi):
    """The polygon where the plane n . x = d cuts the box lo <= x <= hi (lo, hi are 3-tuples)."""
    corners = [(x, y, z) for x in (lo[0], hi[0]) for y in (lo[1], hi[1]) for z in (lo[2], hi[2])]
    pts = []
    for i, p in enumerate(corners):
        for q in corners[i + 1:]:
            if sum(1 for a, b in zip(p, q) if a != b) != 1:
                continue
            fp, fq = dot(n, p) - d, dot(n, q) - d
            if abs(fp) < 1e-12:
                pts.append(p)
            elif fp * fq < 0:
                t = fp / (fp - fq)
                pts.append(add(p, tuple(b - a for a, b in zip(p, q)), t))
    uniq = []
    for p in pts:
        if all(max(abs(a - b) for a, b in zip(p, q)) > 1e-9 for q in uniq):
            uniq.append(p)
    c = tuple(sum(p[k] for p in uniq) / len(uniq) for k in range(3))
    u = add(uniq[0], c, -1)
    w = cross(n, u)
    uniq.sort(key=lambda p: math.atan2(dot(add(p, c, -1), w), dot(add(p, c, -1), u)))
    return uniq


def line_in_box(p0, v, lo, hi):
    """The segment of the line p0 + t v inside the box."""
    t0, t1 = -1e9, 1e9
    for k in range(3):
        if abs(v[k]) < 1e-12:
            continue
        a, b = (lo[k] - p0[k]) / v[k], (hi[k] - p0[k]) / v[k]
        t0, t1 = max(t0, min(a, b)), min(t1, max(a, b))
    return add(p0, v, t0), add(p0, v, t1)


def solve3(rows):
    """Solve a 3 by 3 system [A | b] in exact arithmetic; rows are lists of four numbers."""
    m = [[Fraction(x) for x in r] for r in rows]
    for c in range(3):
        p = next(i for i in range(c, 3) if m[i][c] != 0)
        m[c], m[p] = m[p], m[c]
        m[c] = [x / m[c][c] for x in m[c]]
        for i in range(3):
            if i != c:
                m[i] = [a - m[i][c] * b for a, b in zip(m[i], m[c])]
    return tuple(r[3] for r in m)


def meet_line(n1, d1, n2, d2):
    """A point and the direction of the line where two planes meet."""
    v = cross(n1, n2)
    p = solve3([list(n1) + [d1], list(n2) + [d2], list(v) + [0]])
    return tuple(float(t) for t in p), v


def box_edges(lo, hi):
    corners = [(x, y, z) for x in (lo[0], hi[0]) for y in (lo[1], hi[1]) for z in (lo[2], hi[2])]
    return [(p, q) for i, p in enumerate(corners) for q in corners[i + 1:]
            if sum(1 for a, b in zip(p, q) if a != b) == 1]


# Line weights of the book: curves and lines 1.2 pt, vectors 0.8 pt, construction 0.4 pt.
CURVE = "line width=1.2pt"
VECTOR = "line width=0.8pt"
CONSTR = "line width=0.4pt"
ARROW = "-{Stealth[length=5pt, width=4pt]}"


def panel_label(x, y, letter, words) -> str:
    """The caption under a panel: (a) and a few words."""
    return f"\\node[ink, font=\\small, anchor=north] at ({f(x)},{f(y)}) {{({letter}) {words}}};"
