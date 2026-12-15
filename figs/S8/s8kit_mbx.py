"""The kit of S8, Chapter 7 (Find the missing number: equations with a box). It has no figure of its own.

Helpers on a Canvas of mhb.figlib, in the units of the canvas (about a centimetre at print size).

    check    stops the build when a computed number is not the expected one
    bag      a sack tied at the top, with a ? (or a letter) on it: it holds an unknown number of cubes
    cube     a small cube seen from the front, with its top and side faces; dashed when it has been taken off
    balance  a balance scale with bags and cubes on its pans, level or tipped
    strip    a bar cut into parts, each with its label, and an optional brace with the whole over it
    layers   nested boxes around the unknown: each step of a rule wraps the box in one more layer
    card     a rounded card with math on it
"""

from __future__ import annotations

import math

from mhb.figlib import style, tint

THIN = 0.5
LINE = style.CHILD
BAG = tint("accent", 0.55)
LIGHT = tint("accent", 0.85)
CUBE = tint("accent", 0.8)


def check(what: str, got, want):
    if got != want:
        raise ValueError(f"{what}: got {got}, want {want}")


def bag(c, p, s: float = 1.0, text: str = "?", size: str = "large"):
    """A sack of height about s standing with its bottom middle at p, tied at the neck, with `text` on it."""
    x, y = p
    w = 0.42 * s
    body = [(x - 0.12 * s, y + 0.78 * s), (x - w, y + 0.5 * s), (x - w * 0.95, y + 0.12 * s), (x - w * 0.6, y),
            (x + w * 0.6, y), (x + w * 0.95, y + 0.12 * s), (x + w, y + 0.5 * s), (x + 0.12 * s, y + 0.78 * s)]
    c.path(body, color="ink", width=LINE, fill=BAG, closed=True, smooth=True)
    # the neck and the frill above the string
    c.polygon([(x - 0.12 * s, y + 0.78 * s), (x - 0.2 * s, y + 0.95 * s), (x, y + 0.88 * s),
               (x + 0.2 * s, y + 0.95 * s), (x + 0.12 * s, y + 0.78 * s)], color="ink", width=THIN, fill=BAG)
    c.path([(x - 0.14 * s, y + 0.79 * s), (x + 0.14 * s, y + 0.79 * s)], color="ink", width=1.2)
    c.label((x, y + 0.38 * s), text, pos="center", size=size)


def cube(c, p, u: float = 0.36, ghost: bool = False):
    """A cube of side u with its lower left front corner at p. A ghost is a dashed outline: a cube taken off."""
    x, y = p
    d = 0.22 * u
    if ghost:
        c.polygon([(x, y), (x + u, y), (x + u, y + u), (x, y + u)], color="muted", width=THIN, dash="dashed")
        return
    c.polygon([(x, y + u), (x + d, y + u + d), (x + u + d, y + u + d), (x + u, y + u)], color="ink", width=THIN,
              fill=tint("accent", 0.6))
    c.polygon([(x + u, y), (x + u + d, y + d), (x + u + d, y + u + d), (x + u, y + u)], color="ink", width=THIN,
              fill=tint("accent", 0.45))
    c.polygon([(x, y), (x + u, y), (x + u, y + u), (x, y + u)], color="ink", width=THIN, fill=CUBE)


def pile_width(n: int, u: float = 0.36, per_row: int = 5) -> float:
    cols = min(n, per_row)
    return cols * (u + 0.05) + 0.22 * u


def pile(c, p, n: int, u: float = 0.36, per_row: int = 5, ghosts: int = 0):
    """n cubes (the last `ghosts` of them dashed) in rows of per_row from the lower left corner p, filling the
    bottom row first. Gives back the height."""
    x, y = p
    for k in range(n):
        r, q = divmod(k, per_row)
        cube(c, (x + q * (u + 0.05), y + r * (u + 0.05)), u, ghost=k >= n - ghosts)
    rows = math.ceil(n / per_row) if n else 0
    return rows * (u + 0.05)


def side_width(bags: int, cubes: int, s: float, u: float, per_row: int) -> float:
    w = bags * 0.9 * s
    if cubes:
        w += pile_width(cubes, u, per_row) + (0.15 if bags else 0)
    return w


def balance(c, left, right, at=(0, 0), tilt: float = 0.0, arm: float | None = None, s: float = 0.9,
            u: float = 0.36, per_row: int = 5, bag_text: str = "?", h: float = 2.3, drop: float = 1.15):
    """A balance scale. left and right are (bags, cubes) or (bags, cubes, ghosts): the bags first, then a pile
    of cubes; the last `ghosts` cubes are dashed (taken off). tilt in degrees, positive when the left side is
    lower. `at` is the foot of the stand. Gives back the middles of the two pans."""
    x, y = at
    sides = [tuple(left) + (0,) * (3 - len(left)), tuple(right) + (0,) * (3 - len(right))]
    widths = [side_width(b, n, s, u, per_row) for b, n, _ in sides]
    half = [max(0.9, w / 2 + 0.2) for w in widths]
    if arm is None:
        arm = max(half) + 0.35
    top = (x, y + h)
    # the stand
    c.polygon([(x - 0.6, y), (x + 0.6, y), (x + 0.1, y + 0.28), (x - 0.1, y + 0.28)], color="ink", width=LINE,
              fill=tint("ink", 0.8))
    c.path([(x, y + 0.28), top], color="ink", width=2.2)
    t = math.radians(tilt)
    dx, dy = math.cos(t), math.sin(t)
    ends = [(x - arm * dx, top[1] - arm * dy), (x + arm * dx, top[1] + arm * dy)]
    c.path(ends, color="ink", width=2.4)
    c.circle(top, 0.1, color="ink", width=THIN, fill="white")
    # a pointer that shows level or not
    c.path([top, (x - 0.35 * math.sin(t), top[1] + 0.35 * math.cos(t))], color="accent", width=1.4)
    mids = []
    for (bx, by), (nb, nc, ng), hw in zip(ends, sides, half, strict=True):
        pan = by - drop
        for sgn in (-1, 1):
            c.path([(bx, by), (bx + sgn * (hw - 0.15), pan)], color="muted", width=THIN)
        c.path([(bx - hw, pan), (bx + hw, pan)], color="ink", width=2.2)
        w = side_width(nb, nc, s, u, per_row)
        x0 = bx - w / 2
        for k in range(nb):
            bag(c, (x0 + (k + 0.5) * 0.9 * s, pan + 0.03), s=s, text=bag_text)
        if nc:
            pile(c, (x0 + nb * 0.9 * s + (0.15 if nb else 0), pan + 0.03), nc, u, per_row, ghosts=ng)
        mids.append((bx, pan))
    return mids


def strip(c, parts, labels, at=(0, 0), unit: float = 0.5, h: float = 0.7, fills=None, total: str = "",
          dashed=(), size: str = "large"):
    """A bar cut into parts of the given lengths (in units), each with its label. The parts (counted from 0) in
    `dashed` are dashed boxes, for an unknown. total goes over a brace above the bar. Gives back the right end."""
    x0, y0 = at
    x = x0
    for i, p in enumerate(parts):
        fill = fills[i] if fills else (LIGHT if i % 2 == 0 else "white")
        kw = {"dash": "dashed"} if i in dashed else {}
        c.polygon([(x, y0), (x + p * unit, y0), (x + p * unit, y0 + h), (x, y0 + h)], color="ink", width=LINE,
                  fill=fill, **kw)
        if labels[i]:
            c.label((x + p * unit / 2, y0 + h / 2), labels[i], pos="center", size=size)
        x += p * unit
    if total:
        c.brace((x0, y0 + h + 0.1), (x, y0 + h + 0.1), total, size=size)
    return x


def layers(c, steps, at=(0, 0), core: float = 0.9, pad: float = 0.55, top: float = 0.55, inner: str = r"\mdlgwhtsquare",
           size: str = "large"):
    """Nested boxes: the unknown in the middle, and around it one layer for each step of `steps` (the first step
    is the innermost layer). Each layer has its step written in its top band. Gives back the outer corners."""
    x, y = at
    w = h = core
    x0, y0, x1, y1 = x - w / 2, y - h / 2, x + w / 2, y + h / 2
    boxes = [(x0, y0, x1, y1)]
    for k in range(len(steps)):
        x0, y0, x1, y1 = x0 - pad, y0 - pad * 0.6, x1 + pad, y1 + top
        boxes.append((x0, y0, x1, y1))
    n = len(boxes)
    for k in range(n - 1, -1, -1):
        bx0, by0, bx1, by1 = boxes[k]
        fill = "white" if k == 0 else tint("accent", 0.9 - 0.2 * (k - 1))
        c.rounded_rect(bx0, by0, bx1, by1, 0.1, color="ink", width=LINE, fill=fill)
        if k:
            c.label(((bx0 + bx1) / 2, by1 - top / 2 + 0.04), steps[k - 1], pos="center", size=size)
    c.label((x, y), inner, pos="center", size="Large")
    return boxes[-1]


def card(c, p, text: str, w: float = 1.6, h: float = 0.65, fill="white", size: str = "large", dash=None):
    """A rounded card centred at p with `text` (math) on it."""
    kw = {"dash": dash} if dash else {}
    c.rounded_rect(p[0] - w / 2, p[1] - h / 2, p[0] + w / 2, p[1] + h / 2, 0.1, color="ink", width=0.8,
                   fill=fill, **kw)
    c.label(p, text, pos="center", size=size)
