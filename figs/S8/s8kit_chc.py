"""The kit of S8, Chapter 10 (Likely or unlikely?). It has no figure of its own.

Helpers on a Canvas of mhb.figlib, in the units of the canvas (about a centimetre at print size).

    check    stops the build when a computed number is not the expected one
    COLOUR   the colours of the book's words: "blue" is series 1, "red" is series 5, "orange" is series 2
    spinner  a spinner: a circle cut into slices of given sizes, each with a colour and a word, and an arrow
    bag      a bag drawn as a rounded sack, with counters of given colours inside it
    line     the chance line from "impossible" to "certain", with marks above it
    sums     the table of the sums of two dice, with the cells of some sums filled
"""

from __future__ import annotations

import math

from mhb.figlib import style, tint

COLOUR = {"blue": "series1", "red": "series5", "orange": "series2", "green": "series3"}
FILL = {k: tint(v, 0.55) for k, v in COLOUR.items()}
FILL["white"] = "white"
THIN = 0.5


def check(what: str, got, want):
    if got != want:
        raise ValueError(f"{what}: got {got}, want {want}")


def _pt(at, r, a):
    return (at[0] + r * math.cos(math.radians(a)), at[1] + r * math.sin(math.radians(a)))


def spinner(c, sizes, colours, words=None, at=(0, 0), r: float = 1.0, arrow: float = 40, start: float = 90,
            size: str = "footnotesize"):
    """Slices of the given sizes (any units; they are shared out over the full turn), clockwise from `start`."""
    total = sum(sizes)
    a = start
    for i, s in enumerate(sizes):
        b = a - 360 * s / total
        n = max(2, int(abs(a - b) / 3))
        pts = [at] + [_pt(at, r, a + (b - a) * k / n) for k in range(n + 1)]
        c.polygon(pts, color="ink", width=THIN, fill=FILL[colours[i]])
        if words and words[i]:
            c.label(_pt(at, 0.62 * r, (a + b) / 2), words[i], pos="center", size=size, math=False)
        a = b
    c.circle(at, r, color="ink", width=0.8)
    tip = _pt(at, 0.8 * r, arrow)
    c.path([at, tip], color="ink", width=1.4, arrow="->")
    c.circle(at, 0.07 * r, color="ink", fill="ink")


def bag(c, colours, at=(0, 0), w: float = 1.8, h: float = 1.5, cols: int = 4, r: float = 0.13,
        name: str = "", size: str = "footnotesize"):
    """A sack whose bottom middle is `at`, with a counter for each colour in the list."""
    x, y = at
    hb = 0.78 * h
    c.rounded_rect(x - w / 2, y, x + w / 2, y + hb, 0.3, color="ink", width=0.8, fill=tint("light", 0.6))
    c.polygon([(x - 0.18 * w, y + hb), (x + 0.18 * w, y + hb), (x + 0.08 * w, y + 0.88 * h),
               (x - 0.08 * w, y + 0.88 * h)], color="ink", width=0.8, fill=tint("light", 0.6))
    c.polygon([(x - 0.08 * w, y + 0.88 * h), (x + 0.08 * w, y + 0.88 * h), (x + 0.2 * w, y + h),
               (x - 0.2 * w, y + h)], color="ink", width=0.8, fill=tint("light", 0.6))
    c.path([(x - 0.1 * w, y + 0.88 * h), (x + 0.1 * w, y + 0.88 * h)], color="ink", width=1.6)
    rows = (len(colours) + cols - 1) // cols
    step = 2.3 * r
    for i, col in enumerate(colours):
        row, k = divmod(i, cols)
        n_in_row = min(cols, len(colours) - row * cols)
        px = x + (k - (n_in_row - 1) / 2) * step
        py = y + 0.2 + r + (rows - 1 - row) * step
        c.circle((px, py), r, color="ink", width=THIN, fill=FILL[col])
    if name:
        c.label((x, y), name, pos="below", size=size, math=False, gap=2.5)


WORDS = ["impossible", "unlikely", "even chance", "likely", "certain"]


def line(c, x0: float, x1: float, y: float = 0.0, words=WORDS, size: str = "footnotesize", ends=True):
    """The chance line: a bar from x0 to x1 with ticks at the quarter places and a word under each tick."""
    c.path([(x0, y), (x1, y)], color="ink", width=1.0)
    for k, wd in enumerate(words):
        x = x0 + (x1 - x0) * k / (len(words) - 1)
        c.path([(x, y - 0.12), (x, y + 0.12)], color="ink", width=0.8)
        c.label((x, y - 0.12), wd, pos="below", size=size, math=False, gap=2.0)
    if ends:
        c.label((x0, y + 0.12), "0", pos="above", size=size, gap=1.5)
        c.label(((x0 + x1) / 2, y + 0.12), r"\tfrac{1}{2}", pos="above", size=size, gap=1.5)
        c.label((x1, y + 0.12), "1", pos="above", size=size, gap=1.5)


def sums(c, at=(0, 0), u: float = 0.42, marked=(), size: str = "footnotesize"):
    """The 6 by 6 table of the sums of two dice. Row i is the first die, column j the second. The cells whose sum is
    in `marked` are filled. Gives back the count of each sum from 2 to 12."""
    x0, y0 = at
    count = {s: 0 for s in range(2, 13)}
    for i in range(1, 7):
        c.label((x0 - 0.5 * u, y0 - (i - 0.5) * u), str(i), pos="center", size=size)
        c.label((x0 + (i - 0.5) * u, y0 + 0.5 * u), str(i), pos="center", size=size)
        for j in range(1, 7):
            s = i + j
            count[s] += 1
            x, y = x0 + (j - 1) * u, y0 - i * u
            fill = FILL["blue"] if s in marked else "white"
            c.polygon([(x, y), (x + u, y), (x + u, y + u), (x, y + u)], color="ink", width=THIN, fill=fill)
            c.label((x + u / 2, y + u / 2), str(s), pos="center", size=size)
    c.path([(x0 - u, y0), (x0 + 6 * u, y0)], color="ink", width=style.AXIS)
    c.path([(x0, y0 + u), (x0, y0 - 6 * u)], color="ink", width=style.AXIS)
    c.label((x0 - 0.5 * u, y0 + 0.5 * u), "+", pos="center", size=size)
    return count
