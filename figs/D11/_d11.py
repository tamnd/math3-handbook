"""Helpers for the figures of D11: points on a circle, the chords between them and the regions they make.

A figure program imports this file with

    import os, sys
    sys.path.insert(0, os.path.dirname(__file__))
    from _d11 import ...

The regions of a disc cut by chords are counted by Euler's formula, as in examples/D11/smallcases: the vertices are
the points on the circle and the distinct points where chords meet inside, each chord has one edge more than it has
inner points, the circle gives one arc for each point, and F = E - V + 2 counts the face outside as well.
"""

from __future__ import annotations

import math


def on_circle(angles_deg, r: float = 1.0, centre=(0.0, 0.0)):
    """The points of the circle (centre, r) at the given angles in degrees."""
    cx, cy = centre
    return [(cx + r * math.cos(math.radians(a)), cy + r * math.sin(math.radians(a))) for a in angles_deg]


def _side(a, b, c) -> float:
    return (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])


def chord_cross(p, q, r, s):
    """The point where the chords pq and rs cross inside the circle, or None."""
    d1, d2, d3, d4 = _side(p, q, r), _side(p, q, s), _side(r, s, p), _side(r, s, q)
    if d1 * d2 >= 0 or d3 * d4 >= 0:
        return None
    t = d1 / (d1 - d2)
    return (r[0] + t * (s[0] - r[0]), r[1] + t * (s[1] - r[1]))


def chords(pts):
    """All chords between the points, as pairs of points."""
    return [(pts[i], pts[j]) for i in range(len(pts)) for j in range(i + 1, len(pts))]


def inner_points(pts):
    """The distinct points where chords meet inside the disc, each with the number of chords through it."""
    out: list[list] = []
    cs = chords(pts)
    for a in range(len(cs)):
        for b in range(a + 1, len(cs)):
            x = chord_cross(*cs[a], *cs[b])
            if x is None:
                continue
            for y in out:
                if math.dist(x, y[0]) < 1e-9:
                    y[1].update((a, b))
                    break
            else:
                out.append([x, {a, b}])
    return [(x, len(s)) for x, s in out]


def regions(pts) -> int:
    """The number of regions of the disc, by Euler's formula."""
    n = len(pts)
    cs = chords(pts)
    on = [0] * len(cs)
    inner = []
    for a in range(len(cs)):
        for b in range(a + 1, len(cs)):
            x = chord_cross(*cs[a], *cs[b])
            if x is None:
                continue
            for k, y in enumerate(inner):
                if math.dist(x, y[0]) < 1e-9:
                    break
            else:
                inner.append((x, set()))
                k = len(inner) - 1
            inner[k][1].update((a, b))
    for x, s in inner:
        for c in s:
            on[c] += 1
    v = n + len(inner)
    e = n + sum(k + 1 for k in on)
    return e - v + 2 - 1


def binom(n: int, k: int) -> int:
    return math.comb(n, k) if 0 <= k <= n else 0


def inversions(p) -> int:
    """The number of pairs i < j with p[i] > p[j]."""
    return sum(1 for i in range(len(p)) for j in range(i + 1, len(p)) if p[i] > p[j])


def sliding_board(c, x0: float, y0: float, rows, s: float = 0.32, mark=(), fill=None, size: str = "footnotesize"):
    """A board of a sliding puzzle with its lower left corner at (x0, y0): rows is a list of rows of tiles, top row
    first, with 0 for the blank. The tiles in mark get the accent tint, the blank stays white."""
    from mhb.figlib import tint
    n = len(rows)
    for r, row in enumerate(rows):
        for k, t in enumerate(row):
            x, y = x0 + k * s, y0 + (n - 1 - r) * s
            if t == 0:
                c.polygon([(x, y), (x + s, y), (x + s, y + s), (x, y + s)], color="light", width=0.4)
                continue
            f = tint("accent", 0.65) if t in mark else (fill or tint("accent", 0.9))
            c.polygon([(x, y), (x + s, y), (x + s, y + s), (x, y + s)], color="ink", width=0.5, fill=f)
            c.label((x + s / 2, y + s / 2), str(t), pos="center", size=size)


# The Catalan objects of Chapter 7, as in examples/D11/catalan. A binary tree is None or a pair (L, R).

def dyck_words(n: int):
    """The Dyck words of length 2n in the letters U and D, in alphabetical order."""
    out = []

    def grow(w, up, down):
        if up == down == n:
            out.append(w)
            return
        if down < up:
            grow(w + "D", up, down + 1)
        if up < n:
            grow(w + "U", up + 1, down)

    grow("", 0, 0)
    return out


def parse_dyck(w: str):
    """The binary tree of a Dyck word: cut w = U w1 D w2 at its first return to the axis."""
    if not w:
        return None
    h = 0
    for i, ch in enumerate(w):
        h += 1 if ch == "U" else -1
        if h == 0:
            return (parse_dyck(w[1:i]), parse_dyck(w[i + 1:]))
    raise ValueError(w)


def tree_word(t) -> str:
    """The Dyck word U w(L) D w(R) of a binary tree."""
    return "" if t is None else "U" + tree_word(t[0]) + "D" + tree_word(t[1])


def tree_size(t) -> int:
    return 0 if t is None else 1 + tree_size(t[0]) + tree_size(t[1])


def tree_triangles(t, i: int = 0, j: int | None = None):
    """The triangulation of the polygon with corners i, ..., j for the tree t: the root is the triangle on the side
    (i, j), with third corner k = i + 1 + size(L)."""
    if j is None:
        j = tree_size(t) + 1
    if t is None:
        return []
    k = i + 1 + tree_size(t[0])
    return [(i, k, j)] + tree_triangles(t[0], i, k) + tree_triangles(t[1], k, j)


def tree_bracket(t, leaves: str = "abcdefghij") -> str:
    """The bracketing of a product of leaves for the tree t: a node is (X Y) of its left and right parts."""
    def go(t, start):
        if t is None:
            return leaves[start], start + 1
        x, s = go(t[0], start)
        y, s = go(t[1], s)
        return "(" + x + y + ")", s
    return go(t, 0)[0]


def tree_layout(t, x0: float = 0.0, dx: float = 1.0, dy: float = 1.0):
    """Places for the nodes of a binary tree, in the order of the inner walk (left, node, right), and its edges.
    Returns (places, edges, root place) with the root at height 0 and children below it."""
    places, edges = [], []

    def go(t, depth):
        if t is None:
            return None
        left = go(t[0], depth + 1)
        me = (x0 + dx * len(places), -dy * depth)
        places.append(me)
        right = go(t[1], depth + 1)
        for ch in (left, right):
            if ch is not None:
                edges.append((me, ch))
        return me

    root = go(t, 0)
    return places, edges, root


def dyck_points(w: str, x0: float = 0.0, y0: float = 0.0, s: float = 1.0):
    """The corners of the path of a Dyck word, with steps (s, s) and (s, -s)."""
    pts = [(x0, y0)]
    for ch in w:
        x, y = pts[-1]
        pts.append((x + s, y + (s if ch == "U" else -s)))
    return pts


# The boards of Chapter 8. A cell is a pair (x, y) of integers, with x the column from the left and y the row from
# the bottom; the cell (x, y) is the square [x, x + 1] by [y, y + 1], drawn at the scale s from the corner (x0, y0).


def square(c, x0: float, y0: float, cell, s: float, fill=None, color="light", width: float = 0.4):
    """Draw the cell as a square."""
    x, y = x0 + cell[0] * s, y0 + cell[1] * s
    c.polygon([(x, y), (x + s, y), (x + s, y + s), (x, y + s)], fill=fill, color=color, width=width)


def tile_edges(tiles):
    """The unit edges that bound the tiles: each edge of a cell whose neighbour across it lies in another tile or in
    no tile. An edge is a pair of corners."""
    owner = {cell: k for k, t in enumerate(tiles) for cell in t}
    assert len(owner) == sum(len(t) for t in tiles), "the tiles overlap"
    out = []
    for (x, y), k in owner.items():
        for (dx, dy), e in (((1, 0), ((x + 1, y), (x + 1, y + 1))), ((-1, 0), ((x, y), (x, y + 1))),
                            ((0, 1), ((x, y + 1), (x + 1, y + 1))), ((0, -1), ((x, y), (x + 1, y)))):
            if owner.get((x + dx, y + dy)) != k:
                out.append(e)
    return out


def draw_tiles(c, x0: float, y0: float, tiles, s: float, fill=None, width: float = 1.0, color="ink"):
    """Draw the tiles: each cell filled by fill(k, cell) for its tile k (white when fill is None), with a light grid,
    and a heavy outline around each tile."""
    for k, t in enumerate(tiles):
        for cell in t:
            square(c, x0, y0, cell, s, fill=fill(k, cell) if fill else None)
    for (a, b) in tile_edges(tiles):
        c.segment((x0 + a[0] * s, y0 + a[1] * s), (x0 + b[0] * s, y0 + b[1] * s), color=color, width=width)


def is_tiling(tiles, region) -> bool:
    """Whether the tiles cover the set of cells region, each cell exactly once."""
    cells = [cell for t in tiles for cell in t]
    return len(cells) == len(set(cells)) and set(cells) == set(region)


def shape_key(cells):
    """The cells moved so that the lowest x and the lowest y are 0, sorted: two tiles with the same key are
    translates of each other."""
    mx, my = min(x for x, _ in cells), min(y for _, y in cells)
    return tuple(sorted((x - mx, y - my) for x, y in cells))


def orientations(cells):
    """The keys of the eight rotations and reflections of a tile, without repeats."""
    out = set()
    pts = list(cells)
    for _ in range(4):
        pts = [(-y, x) for x, y in pts]
        out.add(shape_key(pts))
        out.add(shape_key([(-x, y) for x, y in pts]))
    return out


def domino_tilings(region):
    """All tilings of the set of cells region by dominoes, each a list of pairs of cells. The first free cell in the
    order of (x, y) is covered to the right or upwards."""
    region = set(region)
    out = []

    def go(free, acc):
        if not free:
            out.append(list(acc))
            return
        x, y = min(free)
        for q in ((x + 1, y), (x, y + 1)):
            if q in free:
                go(free - {(x, y), q}, acc + [[(x, y), q]])

    go(frozenset(region), [])
    return out
