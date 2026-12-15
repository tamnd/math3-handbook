"""Helpers of S2, Chapter 9 (centimetres and metres). It has no figure of its own; the kit of the volume is s2kit.

    pencil     a pencil lying from x0 to x1, with the eraser at x0 and the tip at x1
    straw      a straw lying from x0 to x1: a thin bar with a stripe
    stick_m    a metre stick standing up, in ten parts of ten centimetres
"""

from __future__ import annotations

from mhb.figlib import tint

from s2kit import FILL, LINE, THIN


def pencil(c, x0: float, x1: float, y: float, h: float = 0.36, fill: str = FILL):
    """A pencil that lies on y (its lowest edge), from the end of the eraser at x0 to the tip at x1. The body,
    the eraser and the cone of the tip are drawn so that the length is exactly x1 - x0."""
    tip = min(0.9 * h * 1.6, 0.35 * (x1 - x0))
    er = min(0.8 * h, 0.15 * (x1 - x0))
    c.polygon([(x0, y), (x0 + er, y), (x0 + er, y + h), (x0, y + h)], color="ink", width=LINE,
              fill=tint("accent", 0.85))
    c.polygon([(x0 + er, y), (x1 - tip, y), (x1 - tip, y + h), (x0 + er, y + h)], color="ink", width=LINE, fill=fill)
    c.segment((x0 + er, y + h / 2), (x1 - tip, y + h / 2), color="ink", width=0.3)
    c.polygon([(x1 - tip, y), (x1, y + h / 2), (x1 - tip, y + h)], color="ink", width=LINE, fill="white")
    c.polygon([(x1 - tip / 3, y + h / 3), (x1, y + h / 2), (x1 - tip / 3, y + 2 * h / 3)], color="ink", width=0.3,
              fill="ink")


def straw(c, x0: float, x1: float, y: float, h: float = 0.22, fill: str = FILL):
    """A straw that lies on y, from x0 to x1, with a white stripe along it."""
    c.polygon([(x0, y), (x1, y), (x1, y + h), (x0, y + h)], color="ink", width=LINE, fill=fill)
    c.segment((x0, y + h / 2), (x1, y + h / 2), color="white", width=1.2)


def stick_m(c, x: float, y: float, u: float, w: float = 0.3) -> float:
    """A metre stick of width w standing on (x, y): ten parts of ten centimetres (each 10 u high) in two tints, so
    that the ten parts show, with a short mark at each centimetre on the right edge. Gives back the height, 100 u."""
    for k in range(10):
        y0 = y + 10 * u * k
        c.polygon([(x, y0), (x + w, y0), (x + w, y0 + 10 * u), (x, y0 + 10 * u)], color="ink", width=THIN,
                  fill=FILL if k % 2 == 0 else tint("accent", 0.85))
    for v in range(1, 100):
        ln = 0.4 * w if v % 5 == 0 else 0.2 * w
        c.segment((x + w - ln, y + v * u), (x + w, y + v * u), color="ink", width=0.25)
    c.polygon([(x, y), (x + w, y), (x + w, y + 100 * u), (x, y + 100 * u)], color="ink", width=LINE)
    return 100 * u
