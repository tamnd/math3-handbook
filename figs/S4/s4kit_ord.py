"""Helpers for the figures of S4, Chapter 7 (the order of operations). It has no @figure, so it draws nothing by
itself, and its name does not start with _, so a change here draws again only the figures that import it.

    rect            a rectangle with an outline and a fill
    pack            a pack of stickers: a rounded box with n counters inside
    tokens          an expression written token by token at computed places, so that a part can be boxed
    value           the value of an expression with the usual order (brackets, then x and /, then + and -)
    left_to_right   the value of an expression worked strictly from left to right, as a simple calculator does

Look: outlines in ink, fills in tints of the accent, so that the picture reads in grey. Labels are short; the
captions say the rest.
"""

from __future__ import annotations

from fractions import Fraction as F

from mhb.figlib import tint
from mhb.figlib.school import counter

LINE = 0.8
THIN = 0.5
FILL = tint("accent", 0.55)
LIGHT = tint("accent", 0.85)
GREY = tint("muted", 0.8)


def rect(c, x0, y0, x1, y1, fill="white", color="ink", width=LINE, dash="solid"):
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color=color, width=width, fill=fill, dash=dash)


def pack(c, x, y, n, cols=2, step=0.5, r=0.17, kind="full"):
    """A pack with n counters in rows of `cols`, its lower left corner at (x, y). Gives back (width, height)."""
    rows = -(-n // cols)
    w, h = cols * step + 0.2, rows * step + 0.2
    c.rounded_rect(x, y, x + w, y + h, 0.12, color="ink", width=LINE, fill=LIGHT)
    for i in range(n):
        r_, k = divmod(i, cols)
        counter(c, (x + 0.1 + step / 2 + k * step, y + h - 0.1 - step / 2 - r_ * step), r, kind)
    return w, h


def width_of(tok: str) -> float:
    """The width of a token on the canvas, in units of about 2 cm at print size: a digit is 0.14 wide, a sign 0.3,
    a bracket 0.1."""
    if tok in "()":
        return 0.1
    if tok.isdigit():
        return 0.14 * len(tok)
    return 0.3


def tokens(c, toks, x, y, box=None, size="large"):
    """Write the tokens of an expression from x at height y. box = (i, j) puts a tinted box behind the tokens i to j
    (j included). Gives back the x of the right end."""
    xs = []
    for t in toks:
        w = width_of(t)
        xs.append((x, x + w))
        x += w + 0.05
    if box is not None:
        i, j = box
        c.rounded_rect(xs[i][0] - 0.07, y - 0.19, xs[j][1] + 0.07, y + 0.19, 0.06, color="accent", width=LINE,
                       fill=LIGHT)
    for t, (a, b) in zip(toks, xs):
        tex = {"x": "\\times", "/": "\\div", "-": "-"}.get(t, t)
        c.label(((a + b) / 2, y), tex, pos="center", size=size)
    return x


def _num(t):
    return F(int(t))


def value(toks) -> F:
    """The value of a list of tokens such as ["5", "+", "3", "x", "4"] with brackets "(" ")", in the usual order."""
    pos = 0

    def expr():
        nonlocal pos
        v = term()
        while pos < len(toks) and toks[pos] in "+-":
            op = toks[pos]
            pos += 1
            w = term()
            v = v + w if op == "+" else v - w
        return v

    def term():
        nonlocal pos
        v = atom()
        while pos < len(toks) and toks[pos] in "x/":
            op = toks[pos]
            pos += 1
            w = atom()
            v = v * w if op == "x" else v / w
        return v

    def atom():
        nonlocal pos
        t = toks[pos]
        pos += 1
        if t == "(":
            v = expr()
            assert toks[pos] == ")"
            pos += 1
            return v
        return _num(t)

    out = expr()
    assert pos == len(toks)
    return out


def left_to_right(toks) -> F:
    """The value when each sign is done at once, from left to right (no brackets), as a simple calculator does."""
    v = _num(toks[0])
    for k in range(1, len(toks), 2):
        op, w = toks[k], _num(toks[k + 1])
        v = {"+": v + w, "-": v - w, "x": v * w, "/": v / w}[op]
    return v
