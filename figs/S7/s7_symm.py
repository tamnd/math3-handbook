"""Helpers for the figures of S7, Chapter 4 (folding and turning: symmetry). It has no @figure, so it draws nothing by
itself, and its name does not start with "_", so only the figures of Chapter 4 that import it depend on it.

reflect() gives the mirror image of a point in a line, and rotate() turns a point about a centre; the figures use
them to build each symmetric shape from one half or one part, and to assert that a shape fits itself. regular()
gives the vertices of a regular polygon. mirror() draws a line of symmetry (dash dot, in the accent colour).
LETTERS holds the strokes of some capital letters on a 2 by 3 box.

Look: outlines in ink, lines of symmetry in the accent colour, fills in tints of the accent, so the picture reads in
grey. Labels at 12 pt (kid size).
"""

from __future__ import annotations

import math

from mhb.figlib import tint
from mhb.figlib import school as sk

LINE = 0.9
THIN = 0.5
SHADE = tint("accent", 0.55)
LIGHT = tint("accent", 0.85)
PAPER = tint("muted", 0.88)

# strokes of capital letters in a box 2 wide and 3 high (x from 0 to 2, y from 0 to 3)
LETTERS = {
    "A": [[(0, 0), (1, 3), (2, 0)], [(0.5, 1.5), (1.5, 1.5)]],
    "H": [[(0, 0), (0, 3)], [(2, 0), (2, 3)], [(0, 1.5), (2, 1.5)]],
    "E": [[(2, 3), (0, 3), (0, 0), (2, 0)], [(0, 1.5), (1.5, 1.5)]],
    "T": [[(0, 3), (2, 3)], [(1, 3), (1, 0)]],
    "M": [[(0, 0), (0, 3), (1, 1.4), (2, 3), (2, 0)]],
    "X": [[(0, 0), (2, 3)], [(0, 3), (2, 0)]],
    "N": [[(0, 0), (0, 3), (2, 0), (2, 3)]],
    "Z": [[(0, 3), (2, 3), (0, 0), (2, 0)]],
    "F": [[(2, 3), (0, 3), (0, 0)], [(0, 1.5), (1.5, 1.5)]],
}
# the lines of symmetry of the letters above, each as two points in the same box
LETTER_LINES = {
    "A": [((1, -0.5), (1, 3.5))],
    "H": [((1, -0.5), (1, 3.5)), ((-0.5, 1.5), (2.5, 1.5))],
    "E": [((-0.5, 1.5), (2.5, 1.5))],
    "T": [((1, -0.5), (1, 3.5))],
    "M": [((1, -0.5), (1, 3.5))],
    "X": [((1, -0.5), (1, 3.5)), ((-0.5, 1.5), (2.5, 1.5))],
    "N": [],
    "Z": [],
    "F": [],
}


def kid(c, size: str = "large"):
    return sk.kid(c, size)


def polar(v, r, deg):
    a = math.radians(deg)
    return (v[0] + r * math.cos(a), v[1] + r * math.sin(a))


def reflect(p, a, b):
    """The mirror image of p in the line through a and b."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    t = ((p[0] - a[0]) * dx + (p[1] - a[1]) * dy) / (dx * dx + dy * dy)
    fx, fy = a[0] + t * dx, a[1] + t * dy
    return (2 * fx - p[0], 2 * fy - p[1])


def rotate(p, c, deg):
    """p turned about c by deg degrees anticlockwise."""
    a = math.radians(deg)
    x, y = p[0] - c[0], p[1] - c[1]
    return (c[0] + x * math.cos(a) - y * math.sin(a), c[1] + x * math.sin(a) + y * math.cos(a))


def regular(n, c=(0.0, 0.0), r=1.0, start=90.0):
    """The vertices of a regular polygon with n sides, centre c, corners at distance r, the first at `start`."""
    return [polar(c, r, start + 360 * k / n) for k in range(n)]


def same_set(ps, qs, eps=1e-6):
    """True when the two lists hold the same points, in any order."""
    if len(ps) != len(qs):
        return False
    return all(any(math.dist(p, q) < eps for q in qs) for p in ps)


def rect(c, x0, y0, x1, y1, fill="white", color="ink", width=LINE, dash="solid"):
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color=color, width=width, fill=fill, dash=dash)


def grid(c, x0, y0, nx, ny, cell=1.0, color="muted", width=0.4):
    for i in range(nx + 1):
        c.segment((x0 + i * cell, y0), (x0 + i * cell, y0 + ny * cell), color=color, width=width)
    for j in range(ny + 1):
        c.segment((x0, y0 + j * cell), (x0 + nx * cell, y0 + j * cell), color=color, width=width)


def mirror(c, p, q, width=1.2):
    """A line of symmetry from p to q."""
    c.segment(p, q, color="accent", width=width, dash="dash dot")


def cells(c, squares, at=(0.0, 0.0), cell=1.0, fill=SHADE):
    """Shade the unit squares (i, j) of square paper."""
    for i, j in squares:
        x, y = at[0] + i * cell, at[1] + j * cell
        rect(c, x, y, x + cell, y + cell, fill=fill, color=fill, width=0.1)


def letter(c, ch, at=(0.0, 0.0), s=0.5, width=2.2, lines=True):
    """A capital letter from LETTERS, scaled by s, with its lines of symmetry when `lines` is set."""
    P = lambda p: (at[0] + s * p[0], at[1] + s * p[1])  # noqa: E731
    if lines:
        for a, b in LETTER_LINES[ch]:
            mirror(c, P(a), P(b), width=0.9)
    for stroke in LETTERS[ch]:
        c.path([P(p) for p in stroke], color="ink", width=width)
