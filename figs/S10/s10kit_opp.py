"""Kit for S10 Chapter 2 (opposites and absolute value): an arch over or under the number line between two
numbers, and a brace for a distance from 0 above or below the line."""

from __future__ import annotations

from fractions import Fraction


def arch(c, X, a, b, y: float = 0.0, up: bool = True, label: str = "", rise: float = 0.6, color: str = "accent",
         dash: str = "solid", arrow: str = "->", size: str = "footnotesize"):
    """An arch with an arrow from the number a to the number b, over the line (up=True) or under it, with an
    optional label (math) at its top."""
    xa, xb = X(a), X(b)
    s = 1 if up else -1
    h = rise * min(1.0, 0.4 + abs(xb - xa) * 0.1)
    pts = [(xa + (xb - xa) * t, y + s * (0.1 + 4 * h * t * (1 - t))) for t in [k / 40 for k in range(41)]]
    c.path(pts, color=color, width=0.9, arrow=arrow, dash=dash)
    if label:
        c.label(((xa + xb) / 2, y + s * (0.1 + h)), label, pos="above" if up else "below", size=size, gap=1.5,
                color=color)


def from_zero(c, X, v, y: float = 0.0, label: str = "", up: bool = False, depth: float = 0.5,
              size: str = "footnotesize"):
    """A brace from 0 to the number v, under the line (or over it with up=True), with its label (math). The brace
    shows the distance of v from 0."""
    assert v != 0
    lo, hi = sorted((Fraction(0), Fraction(v)))
    if up:
        c.brace((X(lo), y + depth), (X(hi), y + depth), label, size=size)
    else:
        c.brace((X(hi), y - depth), (X(lo), y - depth), label, size=size)
