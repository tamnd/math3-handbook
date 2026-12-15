"""Pictures of things for the figures of S9, Chapter 3 (unit rates): a pot of yoghurt, a pack of pots with its price,
and a tank of water.

This module is imported only by the programs s9-urt-*.py, so a change here draws only those figures again."""

from __future__ import annotations

from mhb.figlib import tint

POT_FILL = tint("accent", 0.75)


def pot(c, p, s: float = 0.5):
    """A pot of yoghurt of width s, standing on the point p: a tinted cup, wider at the top, with a white lid."""
    x, y = p
    h = 0.95 * s
    c.polygon([(x - 0.4 * s, y), (x + 0.4 * s, y), (x + 0.5 * s, y + h), (x - 0.5 * s, y + h)], color="ink",
              width=0.6, fill=POT_FILL)
    c.polygon([(x - 0.56 * s, y + h), (x + 0.56 * s, y + h), (x + 0.56 * s, y + h + 0.12 * s),
               (x - 0.56 * s, y + h + 0.12 * s)], color="ink", width=0.6, fill="white")


def pack(c, n: int, at=(0, 0), cols: int = 3, s: float = 0.5, price: str = ""):
    """A pack of n pots in rows of `cols`, in a tray, with the left end of the tray at `at`, and a price tag on the
    right. Gives back the width of the tray."""
    x0, y0 = at
    step = 1.2 * s
    rows = -(-n // cols)
    for k in range(n):
        r, q = divmod(k, cols)
        pot(c, (x0 + step / 2 + q * step, y0 + 0.08 + r * 1.25 * s), s)
    w = cols * step
    c.polygon([(x0 - 0.05, y0), (x0 + w + 0.05, y0), (x0 + w + 0.05, y0 + 0.25 * s), (x0 - 0.05, y0 + 0.25 * s)],
              color="ink", width=0.6, fill="white")
    if price:
        tx, ty = x0 + w + 0.35, y0 + rows * 0.6 * s
        c.polygon([(tx, ty - 0.25), (tx + 0.9, ty - 0.25), (tx + 0.9, ty + 0.25), (tx, ty + 0.25)], color="ink",
                  width=0.6, fill=tint("muted", 0.88))
        c.label((tx + 0.45, ty), price, pos="center", size="normalsize")
    return w


def tank(c, at=(0, 0), w: float = 1.0, h: float = 1.6, full: float = 0.0, top: float = 12, marks=(4, 8, 12)):
    """A tank of water with its bottom left corner at `at`, holding `full` litres of `top` litres. marks: the litres
    with a tick on the right side."""
    x0, y0 = at
    level = h * full / top
    if full:
        c.polygon([(x0, y0), (x0 + w, y0), (x0 + w, y0 + level), (x0, y0 + level)], color=None,
                  fill=tint("accent", 0.6))
    c.path([(x0, y0 + h), (x0, y0), (x0 + w, y0), (x0 + w, y0 + h)], color="ink", width=0.9)
    for m in marks:
        yy = y0 + h * m / top
        c.path([(x0 + w - 0.15, yy), (x0 + w, yy)], color="ink", width=0.5)
