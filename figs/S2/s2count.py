"""Helpers of S2, Chapter 2 (counting to 1000): blocks seen from the side, a bag and a cup of caps, letters on a
number line. It has no figure of its own; the kit of the volume is s2kit.

    slab           a flat seen from the side and above: a box ten small cubes wide and deep, one cube high
    big_cube       the block of a thousand: a box ten small cubes on each side, with the grid of the cubes
    bag, cup, cap  the bags of a hundred caps, the cups of ten caps and the loose caps of the opening story
    letter         a letter over a number line, with a short arrow down to its place
"""

from __future__ import annotations

from s2kit import FILL, LINE, THIN, tint

DX, DY = 0.5, 0.32      # the depth of a box, as a part of its width: to the right and up


def _box(c, x, y, w, h, d, fill):
    """A box: the front face w by h at (x, y), and the top and right faces of depth d."""
    ox, oy = DX * d, DY * d
    c.polygon([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], color="ink", width=LINE, fill=fill)
    c.polygon([(x, y + h), (x + w, y + h), (x + w + ox, y + h + oy), (x + ox, y + h + oy)], color="ink",
              width=LINE, fill=tint("accent", 0.7))
    c.polygon([(x + w, y), (x + w + ox, y + oy), (x + w + ox, y + h + oy), (x + w, y + h)], color="ink",
              width=LINE, fill=tint("accent", 0.4))


def slab(c, x: float, y: float, u: float = 0.16, fill: str = FILL, grid: bool = False):
    """A flat (a hundred) lying down: 10u wide, u high and 10u deep. grid=True draws the lines of the cubes on the
    top face."""
    _box(c, x, y, 10 * u, u, 10 * u, fill)
    if grid:
        ox, oy = DX * u, DY * u
        top = y + u
        for k in range(1, 10):
            c.segment((x + k * u, top), (x + k * u + 10 * ox, top + 10 * oy), color="ink", width=THIN * 0.6)
            c.segment((x + k * ox, top + k * oy), (x + 10 * u + k * ox, top + k * oy), color="ink",
                      width=THIN * 0.6)
    for k in range(1, 10):
        c.segment((x + k * u, y), (x + k * u, y + u), color="ink", width=THIN * 0.6)


def big_cube(c, x: float, y: float, u: float = 0.16, fill: str = FILL):
    """The block of a thousand: 10u on each side, with the lines of the small cubes on the three faces."""
    a = 10 * u
    _box(c, x, y, a, a, a, fill)
    ox, oy = DX * u, DY * u
    w = THIN * 0.6
    for k in range(1, 10):
        c.segment((x + k * u, y), (x + k * u, y + a), color="ink", width=w)                       # front
        c.segment((x, y + k * u), (x + a, y + k * u), color="ink", width=w)
        c.segment((x + k * u, y + a), (x + k * u + 10 * ox, y + a + 10 * oy), color="ink", width=w)  # top
        c.segment((x + k * ox, y + a + k * oy), (x + a + k * ox, y + a + k * oy), color="ink", width=w)
        c.segment((x + a + k * ox, y + k * oy), (x + a + k * ox, y + a + k * oy), color="ink", width=w)  # side
        c.segment((x + a, y + k * u), (x + a + 10 * ox, y + k * u + 10 * oy), color="ink", width=w)


def box_width(w: float, d: float) -> float:
    """The width of a box of front width w and depth d, as _box draws it."""
    return w + DX * d


def cap(c, x: float, y: float, r: float = 0.13, fill: str = FILL):
    """A bottle cap seen from above: a disc with a ring."""
    c.circle((x, y), r, color="ink", width=THIN, fill=fill)
    c.circle((x, y), 0.6 * r, color="ink", width=THIN * 0.7)


def bag(c, x: float, y: float, w: float = 0.9, h: float = 1.1, text: str = "100"):
    """A bag of caps, tied at the top, with its count on it. (x, y) is the bottom left."""
    c.rounded_rect(x, y, x + w, y + 0.8 * h, 0.22 * w, color="ink", width=LINE, fill=tint("accent", 0.6))
    c.polygon([(x + 0.3 * w, y + 0.8 * h), (x + 0.7 * w, y + 0.8 * h), (x + 0.82 * w, y + h),
               (x + 0.18 * w, y + h)], color="ink", width=LINE, fill=tint("accent", 0.6))
    c.segment((x + 0.26 * w, y + 0.82 * h), (x + 0.74 * w, y + 0.82 * h), color="ink", width=1.2)
    c.text((x + w / 2, y + 0.4 * h), text, size="normalsize")


def cup(c, x: float, y: float, w: float = 0.6, h: float = 0.7, text: str = "10"):
    """A cup of ten caps, with its count on it. (x, y) is the bottom left."""
    c.polygon([(x + 0.1 * w, y), (x + 0.9 * w, y), (x + w, y + h), (x, y + h)], color="ink", width=LINE,
              fill="white")
    c.text((x + w / 2, y + 0.45 * h), text, size="footnotesize")


def letter(c, x: float, y: float, text: str, rise: float = 0.75, size: str = "large"):
    """A letter over the point x of a number line at height y, with a short arrow down to the line."""
    c.path([(x, y + rise - 0.12), (x, y + 0.12)], color="accent", width=1.0, arrow="->")
    c.label((x, y + rise), text, pos="above", size=size, color="accent", gap=1.0)
