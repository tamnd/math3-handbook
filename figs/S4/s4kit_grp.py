"""Helpers for the figures of S4, Chapter 2 (reading big numbers in groups of digits). It has no @figure, so it draws
nothing by itself, and its name does not start with _, so a change here draws again only the figures that import it.

    tex                       a whole number in TeX, with thin spaces between groups of three for five digits or more
    groups, groups4           the digits of a number in groups of three (or four), from the right
    rect, card                a box, and a card with a number or a word on it
    chart                     a place value chart with a head over each column, a gap after each group of columns,
                              and tinted cells
    child                     Lan, Ben and Kim, as in S2 and S3
    line_with_ticks, hop      a number line with ticks, and a hop over it
    check                     stop when a count of the picture is not the count of the text

Look: outlines in ink, fills in tints of the accent, so that the picture reads in grey. Labels are short; the
captions say the rest. CJK signs go through cjk(), which sets them in the Fandol Song font of the book.
"""

from __future__ import annotations

import math

import numpy as np

from mhb.figlib import tint

LINE = 0.8
THIN = 0.5
FILL = tint("accent", 0.55)
LIGHT = tint("accent", 0.85)
TOP = tint("accent", 0.7)


def tex(n: int) -> str:
    """3040500 gives 3\\,040\\,500; a number with four digits or less has no space (4752)."""
    s = str(n)
    if len(s) <= 4:
        return s
    return "\\,".join(groups(n))


def groups(n: int, k: int = 3) -> list[str]:
    """The digits of n in groups of k from the right: 3040500 gives ['3', '040', '500']."""
    s = str(n)
    out = []
    while s:
        out.insert(0, s[-k:])
        s = s[:-k]
    assert "".join(out) == str(n) and all(len(g) == k for g in out[1:])
    return out


def groups4(n: int) -> list[str]:
    return groups(n, 4)


def cjk(s: str) -> str:
    """Chinese or Japanese signs for a text label, in the CJK font of the book."""
    return "{\\fontspec{FandolSong-Regular.otf}" + s + "}"


def rect(c, x0, y0, x1, y1, fill="white", color="ink", width=LINE, dash="solid"):
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color=color, width=width, fill=fill, dash=dash)


def card(c, x, y, text, w=0.9, h=1.1, fill="white", size="Large", math=True, r=0.08):
    """A card with its lower left corner at (x, y) and text in the middle."""
    c.rounded_rect(x, y, x + w, y + h, r, color="ink", width=LINE, fill=fill)
    if text:
        c.label((x + w / 2, y + h / 2), text, pos="center", size=size, math=math)


def chart(c, digits: str, heads: list[str], at=(0.0, 0.0), cw=0.62, ch=0.62, hh=None, group=3, gap=0.22,
          shade=(), names=None, size="large", head_size="small", accent=(), nh=0.5):
    """A place value chart. digits has one character for each column (a space leaves the cell empty); heads are the
    words over the columns. After each `group` columns, counted from the right, there is a gap. names, when given,
    are the words over each group, in a row over the heads. Cells whose index (from the left) is in shade are tinted;
    digits whose index is in accent are written in the accent. Gives back the x of the left edge of each cell."""
    hh = ch if hh is None else hh
    n = len(digits)
    assert len(heads) == n
    x0, y0 = at
    xs = []
    x = x0
    for i in range(n):
        if i and (n - i) % group == 0:
            x += gap
        xs.append(x)
        x += cw
    for i in range(n):
        x = xs[i]
        rect(c, x, y0 + ch, x + cw, y0 + ch + hh, fill=LIGHT, width=THIN)
        if heads[i]:
            c.text((x + cw / 2, y0 + ch + hh / 2), heads[i], size=head_size)
        rect(c, x, y0, x + cw, y0 + ch, fill=FILL if i in shade else "white", width=THIN)
        d = digits[i]
        if d != " ":
            c.label((x + cw / 2, y0 + ch / 2), d, pos="center", size=size, color="accent" if i in accent else "ink")
    starts = [i for i in range(n) if i == 0 or (n - i) % group == 0]
    for j, s in enumerate(starts):
        e = starts[j + 1] if j + 1 < len(starts) else n
        rect(c, xs[s], y0, xs[e - 1] + cw, y0 + ch + hh, fill=None, width=LINE)
        if names:
            rect(c, xs[s], y0 + ch + hh, xs[e - 1] + cw, y0 + ch + hh + nh, fill=TOP, width=LINE)
            c.text(((xs[s] + xs[e - 1] + cw) / 2, y0 + ch + hh + nh / 2), names[j], size=head_size)
    return xs


def child(c, x: float, y: float, name: str = "", s: float = 1.6, label: bool = True, size: str = "large"):
    """Lan, Ben or Kim standing on (x, y), as in S2 and S3: Lan has two buns of hair, Ben a cap and Kim a bow, so the
    three differ in shape and not only in tint."""
    fills = {"Lan": tint("accent", 0.7), "Ben": tint("accent", 0.4), "Kim": tint("accent", 0.85)}
    fill = fills.get(name, tint("accent", 0.7))
    hx, hy, r = x, y + 0.92 * s, 0.25 * s
    dark = tint("accent", 0.25)
    if name == "Lan":
        for side in (-1, 1):
            c.circle((hx + side * r * 1.05, hy + r * 0.45), r * 0.38, color="ink", width=THIN, fill=dark)
    body = [(x - 0.3 * s, y), (x - 0.3 * s, y + 0.35 * s)]
    body += [(x + 0.3 * s * math.cos(t), y + 0.35 * s + 0.3 * s * math.sin(t)) for t in np.linspace(math.pi, 0, 19)]
    body += [(x + 0.3 * s, y)]
    c.polygon(body, color="ink", width=THIN, fill=fill)
    c.circle((hx, hy), r, color="ink", width=THIN, fill="white")
    for sx in (-1, 1):
        c.circle((hx + sx * 0.08 * s, hy + 0.03 * s), 0.025 * s, color=None, fill="ink")
    c.arc((hx, hy - 0.03 * s), 0.085 * s, 200, 340, color="ink", width=THIN)
    if name == "Ben":
        cap = [(hx + r * 1.02 * math.cos(t), hy + r * 0.25 + r * 1.02 * math.sin(t)) for t in np.linspace(math.pi, 0, 19)]
        c.polygon(cap, color="ink", width=THIN, fill=dark)
        c.polygon([(hx + r * 0.6, hy + r * 0.25), (hx + r * 1.55, hy + r * 0.25), (hx + r * 1.55, hy + r * 0.38),
                   (hx + r * 0.6, hy + r * 0.38)], color="ink", width=THIN, fill=dark)
    if name == "Kim":
        bx, by = hx + r * 0.55, hy + r * 0.95
        for sx in (-1, 1):
            c.polygon([(bx, by), (bx + sx * 0.2 * s / 1.6, by + 0.11 * s / 1.6), (bx + sx * 0.2 * s / 1.6,
                       by - 0.11 * s / 1.6)], color="ink", width=THIN, fill=dark)
        c.circle((bx, by), 0.045 * s / 1.6, color=None, fill="ink")
    if label and name:
        c.text((x, y - 0.3), name, size=size)


def line_with_ticks(c, a: int, b: int, scale: float, step: int, every: int = 1, y: float = 0.0, x0: float = 0.0,
                    size: str = "normalsize", small: int | None = None, arrows: str = "->", labels=True,
                    over: float = 0.35, fmt=tex) -> callable:
    """A number line from a to b, with a long tick and a number at each `every`-th multiple of `step` and short
    ticks at each multiple of `small`. scale is the length of one unit of the line. Gives back the function that
    turns a number into its x."""
    def X(v: float) -> float:
        return x0 + (v - a) * scale

    c.path([(X(a) - (over if "<" in arrows else 0), y), (X(b) + over, y)], color="ink", width=0.6, arrow=arrows)
    if small:
        for v in range(a, b + 1, small):
            if (v - a) % step:
                c.segment((X(v), y - 0.09), (X(v), y + 0.09), color="ink", width=0.4)
    for i, v in enumerate(range(a, b + 1, step)):
        big = i % every == 0
        c.segment((X(v), y - (0.17 if big else 0.12)), (X(v), y + (0.17 if big else 0.12)), color="ink",
                  width=0.7 if big else 0.5)
        if labels and big:
            c.label((X(v), y - 0.2), fmt(v), pos="below", size=size, gap=1.5)
    return X


def hop(c, xa: float, xb: float, y: float = 0.0, label: str = "", height: float | None = None, below: bool = False,
        size: str = "normalsize", color: str = "accent", dash: str = "solid"):
    """A hop over a number line from xa to xb: an arc with an arrow tip and its label in the middle."""
    s = -1 if below else 1
    hh = height if height is not None else min(1.1, 0.35 + 0.12 * abs(xb - xa))
    t = np.linspace(0, 1, 41)
    pts = np.stack([xa + (xb - xa) * t, y + s * 4 * hh * t * (1 - t)], axis=1)
    c.path(pts[1:-1], color=color, width=1.0, arrow="->", dash=dash)
    if label:
        c.label(((xa + xb) / 2, y + s * hh), label, pos="below" if below else "above", size=size, color=color,
                gap=1.2)


def check(name: str, got, want):
    """Stop the drawing when a count in the picture is not the count of the text."""
    if got != want:
        raise ValueError(f"{name}: the picture has {got}, the text says {want}")
