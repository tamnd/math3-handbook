"""The kit of S8, Chapter 8 (What is a fair share? The mean). It has no figure of its own.

Helpers on a Canvas of mhb.figlib, in the units of the canvas (about a centimetre at print size).

    check    stops the build when a computed number is not the expected one
    mean     the mean of a list of numbers, as a Fraction, so that the checks are exact
    cell     one square of a tower: full, moved (white with a thick ring) or ghost (dashed: an empty place)
    towers   towers of cells side by side, with a name under each and an optional count over it
    level    a dashed line across the towers at a height, with its label on the right
    seesaw   a ruler with numbers, weights standing at some of them, and a wedge under the balance point
    card     a playing card with a number on it
"""

from __future__ import annotations

from fractions import Fraction

from mhb.figlib import style, tint

THIN = 0.5
LINE = style.CHILD
FULL_CELL = tint("accent", 0.6)
LIGHT = tint("accent", 0.85)


def check(what: str, got, want):
    if got != want:
        raise ValueError(f"{what}: got {got}, want {want}")


def mean(xs) -> Fraction:
    return Fraction(sum(xs), len(xs))


def cell(c, x: float, y: float, u: float, kind: str = "full"):
    """The square of side u with its lower left corner at (x, y)."""
    g = 0.04 * u
    pts = [(x + g, y + g), (x + u - g, y + g), (x + u - g, y + u - g), (x + g, y + u - g)]
    if kind == "full":
        c.polygon(pts, color="ink", width=THIN, fill=FULL_CELL)
    elif kind == "moved":
        c.polygon(pts, color="accent", width=1.4, fill="white")
    elif kind == "ghost":
        c.polygon(pts, color="muted", width=THIN, dash="dashed")
    else:
        raise ValueError(kind)


def towers(c, heights, at=(0, 0), u: float = 0.5, gap: float = 0.35, names=None, counts: bool = True,
           kinds=None, size: str = "normalsize", base: bool = True):
    """Towers of heights[i] cells, side by side from the lower left corner `at`. kinds[i], if given, is a list of
    the kind of each cell of tower i, from the bottom (it may be longer than the height, for ghosts on top).
    Gives back the x of the middle of each tower, and the right end."""
    x0, y0 = at
    mids = []
    for i, h in enumerate(heights):
        x = x0 + i * (u + gap)
        ks = kinds[i] if kinds else ["full"] * h
        for j, k in enumerate(ks):
            cell(c, x, y0 + j * u, u, k)
        mids.append(x + u / 2)
        if names:
            c.text((x + u / 2, y0 - 0.08), names[i], pos="below", size=size)
        if counts:
            c.label((x + u / 2, y0 + len(ks) * u), str(h), pos="above", size=size, gap=1.5)
    right = x0 + len(heights) * (u + gap) - gap
    if base:
        c.path([(x0 - 0.2, y0), (right + 0.2, y0)], color="ink", width=0.8)
    return mids, right


def level(c, y: float, x0: float, x1: float, text: str = "", color: str = "accent", size: str = "normalsize"):
    """A dashed line at height y from x0 to x1, with text on its right."""
    c.path([(x0, y), (x1, y)], color=color, width=1.2, dash="dashed")
    if text:
        c.label((x1, y), text, pos="right", color=color, size=size, gap=2)


def seesaw(c, lo: int, hi: int, weights, pivot: float, at=(0, 0), step: float = 0.7, size: str = "normalsize"):
    """A level ruler from lo to hi (its marks `step` apart, the numbers printed on it), with a weight standing at
    each number of `weights` (repeats stack), and a wedge under the point `pivot`. Gives back the x of a number."""
    x0, y0 = at

    def X(v):
        return x0 + (v - lo) * step

    top = y0 + 0.5
    c.rounded_rect(X(lo) - 0.3, y0, X(hi) + 0.3, top, 0.05, color="ink", width=LINE, fill=tint("ink", 0.9))
    for v in range(lo, hi + 1):
        c.path([(X(v), top), (X(v), top - 0.12)], color="ink", width=0.5)
        c.label((X(v), y0 + 0.2), str(v), pos="center", size=size)
    # the wedge under the balance point
    p = X(pivot)
    c.polygon([(p, y0), (p - 0.35, y0 - 0.65), (p + 0.35, y0 - 0.65)], color="ink", width=LINE,
              fill=tint("accent", 0.4))
    c.path([(p - 1.0, y0 - 0.65), (p + 1.0, y0 - 0.65)], color="ink", width=0.8)
    # the weights stand on the ruler; repeats stack
    seen: dict = {}
    for v in weights:
        k = seen.get(v, 0)
        seen[v] = k + 1
        b0 = top + k * 0.45
        c.rounded_rect(X(v) - 0.24, b0 + 0.02, X(v) + 0.24, b0 + 0.43, 0.06, color="ink", width=THIN,
                       fill=FULL_CELL)
    return X


def card(c, p, text: str, w: float = 0.8, h: float = 1.1, fill="white", size: str = "Large", back: bool = False):
    """A playing card centred at p. A card with back=True is face down."""
    x, y = p
    c.rounded_rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, 0.08, color="ink", width=0.8,
                   fill=tint("accent", 0.5) if back else fill)
    if back:
        c.rounded_rect(x - w / 2 + 0.1, y - h / 2 + 0.1, x + w / 2 - 0.1, y + h / 2 - 0.1, 0.05, color="white",
                       width=0.6)
    else:
        c.label((x, y), text, pos="center", size=size)
