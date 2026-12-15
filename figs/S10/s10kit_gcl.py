"""Kit for S10 Chapter 8 (greatest common divisor and least common multiple): a rectangle on a grid of unit
squares, cut into equal square tiles or into squares by Euclid's method, and two overlapping circles that hold
numbers."""

from __future__ import annotations

from mhb.figlib import tint


def rect(c, x0, y0, w, h, fill=None, color="ink", width=0.8):
    c.polygon([(x0, y0), (x0 + w, y0), (x0 + w, y0 + h), (x0, y0 + h)], fill=fill, color=color, width=width)


def grid(c, w: int, h: int, u: float, at=(0, 0)):
    """A w x h rectangle of unit squares, each u wide, with thin grey lines."""
    x0, y0 = at
    for i in range(1, w):
        c.path([(x0 + i * u, y0), (x0 + i * u, y0 + h * u)], color="muted", width=0.25)
    for j in range(1, h):
        c.path([(x0, y0 + j * u), (x0 + w * u, y0 + j * u)], color="muted", width=0.25)


def tiles(c, w: int, h: int, s: int, u: float, at=(0, 0), shade: bool = True):
    """Cover the w x h rectangle with s x s square tiles; asserts that s divides both sides. Gives back the
    number of tiles."""
    assert w % s == 0 and h % s == 0, f"{s} does not divide {w} and {h}"
    x0, y0 = at
    n = 0
    for i in range(w // s):
        for j in range(h // s):
            fill = tint("accent", 0.75 if (i + j) % 2 == 0 else 0.88) if shade else None
            rect(c, x0 + i * s * u, y0 + j * s * u, s * u, s * u, fill=fill, color="accent", width=0.9)
            n += 1
    return n


def two_circles(c, left, both, right, at=(0, 0), r: float = 1.0, gap: float = 1.15, names=("", ""),
                size: str = "small"):
    """Two overlapping circles: the items of left only in the left part, both in the overlap, right only in the
    right part. names are written above the circles."""
    x0, y0 = at
    cl, cr = (x0, y0), (x0 + gap, y0)
    c.circle(cl, r, color="accent", width=0.9)
    c.circle(cr, r, color="accent", width=0.9)
    mid = x0 + gap / 2

    def column(x, items):
        k = len(items)
        for i, t in enumerate(items):
            c.label((x, y0 + (k - 1) * 0.16 - i * 0.32), str(t), pos="center", size=size)

    column(x0 - (r - (gap - r)) / 2 - 0.12 if gap < 2 * r else x0, left)
    column(mid, both)
    column(x0 + gap + (r - (gap - r)) / 2 + 0.12 if gap < 2 * r else x0 + gap, right)
    c.label((x0 - 0.3, y0 + r + 0.12), names[0], pos="above", size=size)
    c.label((x0 + gap + 0.3, y0 + r + 0.12), names[1], pos="above", size=size)
