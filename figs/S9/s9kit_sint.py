"""Kit for S9 Chapter 8 (simple interest): columns of money that grow year by year, drawn to scale, and a graph of
money against years on a grid."""

from __future__ import annotations

from mhb.figlib import tint
from _s9 import nf

PRINCIPAL = tint("muted", 0.8)        # the principal: grey
INTEREST = tint("accent", 0.6)        # interest on the principal
ON_INTEREST = tint("accent", 0.25)    # interest on interest: a darker tint


def stack(c, x: float, parts, w: float = 0.8, top: str = "", below: str = "", cut: bool = False):
    """One column at x (its left side) made of parts = [(height, fill, label), ...] from the bottom up. The caller
    gives the heights from the amounts. top: the label over the column. below: the text under it. cut: the bottom
    part is shortened, so it gets a break mark (two slanted strokes) to say that it is not to scale."""
    y = 0.0
    for i, (h, fill, lab) in enumerate(parts):
        c.polygon([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], color="ink", width=0.7, fill=fill)
        if lab:
            c.label((x + w / 2, y + h / 2), lab, pos="center", size="footnotesize")
        if i == 0 and cut:
            for d in (0.0, 0.1):
                c.path([(x - 0.1, y + h * 0.25 + d - 0.05), (x + w + 0.1, y + h * 0.25 + d + 0.05)], color="ink",
                       width=0.6)
        y += h
    if top:
        c.label((x + w / 2, y), top, pos="above", gap=2.0, size="footnotesize")
    if below:
        c.text((x + w / 2, -0.3), below, pos="center", size="small")
    return y


def grid(c, xmax: int, ymax: float, ystep: float, sx: float, sy: float, xname: str = "", yname: str = "",
         ylabels=True):
    """A grid with axes for a graph of money (up) against years (across), years 0 to xmax, money 0 to ymax."""
    ny = round(ymax / ystep)
    for i in range(xmax + 1):
        c.path([(i * sx, 0), (i * sx, ymax * sy)], color="light", width=0.4, layer=0)
        c.label((i * sx, 0), str(i), pos="below", size="footnotesize", gap=2.5)
    for j in range(ny + 1):
        c.path([(0, j * ystep * sy), (xmax * sx, j * ystep * sy)], color="light", width=0.4, layer=0)
        if ylabels and j:
            c.label((0, j * ystep * sy), nf(round(j * ystep)), pos="left", size="footnotesize", gap=2.5)
    c.path([(0, 0), (xmax * sx + 0.4, 0)], color="ink", width=0.5, arrow="->")
    c.path([(0, 0), (0, ymax * sy + 0.4)], color="ink", width=0.5, arrow="->")
    if xname:
        c.text((xmax * sx / 2, -0.75), xname, pos="center", size="small")
    if yname:
        c.text((0, ymax * sy + 0.65), yname, pos="right", size="small")
