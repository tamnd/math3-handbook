"""Helpers for the string diagrams of F14 Monoidal Categories.

A picture is read from top to bottom, and the product goes from left to right. A layered diagram is a source word and a
list of layers (i, name, source, target): a box with i strands on its left. `words` checks that the layers fit, and
`layered` draws them. The other helpers draw single parts: a strand that goes down, a turn of a bent strand, a box, a
shaded region for a category, and the frame of a picture.
"""

from __future__ import annotations

import numpy as np

from mhb.figlib import style

BOX_W, BOX_H = 0.56, 0.42       # the size of a box, in units of the canvas


def words(source, layers):
    """The words before, between and after the layers, as tuples of letters. A layer that does not fit is an error."""
    out = [tuple(source)]
    for i, name, s, t in layers:
        w = out[-1]
        if w[i:i + len(s)] != tuple(s):
            raise ValueError(f"the layer of {name} does not fit on the word {w}")
        out.append(w[:i] + tuple(t) + w[i + len(s):])
    return out


def down(pts, n: int = 24):
    """Points of a smooth curve through pts, vertical at each of them. If the heights fall, the curve never turns."""
    out = [np.asarray(pts[0], float)]
    for p, q in zip(pts, pts[1:]):
        p, q = np.asarray(p, float), np.asarray(q, float)
        for t in np.linspace(0.0, 1.0, n)[1:]:
            out.append(np.array([p[0] + (q[0] - p[0]) * t * t * (3 - 2 * t), p[1] + (q[1] - p[1]) * t]))
    return out


def turn(x0: float, x1: float, y: float, h: float, n: int = 40):
    """Points of the turn of a bent strand, a half ellipse from (x0, y) to (x1, y). It is open below for h > 0 (a unit)
    and open above for h < 0 (a counit)."""
    m, r = (x0 + x1) / 2, (x1 - x0) / 2
    return [np.array([m - r * np.cos(a), y + h * np.sin(a)]) for a in np.linspace(0.0, np.pi, n)]


def strand(c, pts, color: str = "ink", width: float = style.CURVE, **kw):
    """A strand through points, for example those of down and turn joined to one list."""
    c.path(pts, color=color, width=width, **kw)


def box(c, p, tex: str, w: float = BOX_W, h: float = BOX_H, color: str = "accent"):
    """A white box with a name, on top of the strands that were drawn before it."""
    c.rounded_rect(p[0] - w / 2, p[1] - h / 2, p[0] + w / 2, p[1] + h / 2, 0.08, fill="white", color=color,
                   width=style.CURVE)
    c.label(p, tex, pos="center", size="small")


def shade(c, pts):
    """A shaded region, the second category in a picture for functors."""
    c.region(pts, color="accent", k=0.78)


def frame(c, x0: float, y0: float, x1: float, y1: float):
    """The thin border of a picture, which shows where a white region ends."""
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color="muted", width=style.CONSTR)


def layered(c, source, layers, xs, ys, tails: float = 0.0):
    """Draw a layered diagram. xs[r] has the places of the strands on the border r, and ys[r] is its height. tails
    makes the strands longer above the first and below the last border. Returns the centres of the boxes."""
    ws = words(source, layers)
    assert [len(w) for w in ws] == [len(x) for x in xs] and len(ys) == len(ws)
    centres = []
    for r, (i, name, s, t) in enumerate(layers):
        top, bottom, m, n = ys[r], ys[r + 1], len(s), len(t)
        at = [xs[r][i + j] for j in range(m)] + [xs[r + 1][i + j] for j in range(n)]
        bx = sum(at) / len(at) if at else 0.0
        by = (top + bottom) / 2
        port = lambda j, k: bx + ((j + 1) / (k + 1) - 0.5) * 0.9 * BOX_W
        for j in range(m):
            strand(c, down([(xs[r][i + j], top), (port(j, m), by)]))
        for j in range(n):
            strand(c, down([(port(j, n), by), (xs[r + 1][i + j], bottom)]))
        for j in range(len(ws[r])):
            if j < i or j >= i + m:
                strand(c, down([(xs[r][j], top), (xs[r + 1][j if j < i else j - m + n], bottom)]))
        centres.append((bx, by))
    if tails:
        for x in xs[0]:
            strand(c, [(x, ys[0] + tails), (x, ys[0])])
        for x in xs[-1]:
            strand(c, [(x, ys[-1]), (x, ys[-1] - tails)])
    for p, layer in zip(centres, layers):
        box(c, p, layer[1])
    return centres
