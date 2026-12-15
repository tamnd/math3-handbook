"""Helpers for the figures of S4 Chapter 10 (kilograms, litres and kilometres). It has no @figure, so it draws
nothing by itself, and its name does not start with _, so a change here draws again only the figures of Chapter 10.

    rect       a rectangle with an outline in ink
    unit       the TeX of an amount with its unit, as 2\\,350\\ \\text{m}
    ruler      a ruler in centimetres with a tick at each millimetre; gives back the map from mm to x
    dial       the round dial of a kitchen scale, with a tick at each step and a pointer
    jug        a measuring jug with a mark at each step and water up to a level
    glass      a glass with water up to a part of its height
    bottle     a bottle with a label on it
    sign       a road sign on a post

Look: outlines in ink, fills in tints of the accent, so that the picture reads in grey. Labels are short; the captions
say the rest. Every helper takes whole numbers (millimetres, grams, millilitres) and checks them with assert.
"""

from __future__ import annotations

import math

from mhb.figlib import tint

LINE = 0.8
THIN = 0.5
FILL = tint("accent", 0.55)
LIGHT = tint("accent", 0.85)
WATER = tint("accent", 0.65)


def rect(c, x0, y0, x1, y1, fill="white", color="ink", width=LINE, dash="solid"):
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color=color, width=width, fill=fill, dash=dash)


def big(n: int) -> str:
    """A whole number in TeX, with thin spaces between groups of three when it has five or more digits."""
    s = str(n)
    if len(s) < 5:
        return s
    out = []
    while s:
        out.insert(0, s[-3:])
        s = s[:-3]
    return "\\,".join(out)


def unit(n: int, u: str) -> str:
    """The TeX of the amount n with the unit u, as 2350\\ \\text{m}."""
    return big(n) + "\\ \\text{" + u + "}"


def ruler(c, lo_cm=0, hi_cm=10, u=0.9, at=(0.0, 0.0), h=1.0, size="normalsize", unit_name="cm"):
    """A ruler from lo_cm to hi_cm centimetres; u is the drawing length of 1 cm. The top edge is at y = at[1] and the
    ticks hang down from it: long at each cm, middle at each 5 mm, short at each mm. Gives back the map X(mm)."""
    assert lo_cm < hi_cm
    x0, y0 = at

    def X(mm):
        return x0 + (mm - 10 * lo_cm) * u / 10

    rect(c, X(10 * lo_cm) - 0.3, y0 - h, X(10 * hi_cm) + 0.3, y0, fill=LIGHT)
    for mm in range(10 * lo_cm, 10 * hi_cm + 1):
        t = 0.45 if mm % 10 == 0 else (0.3 if mm % 5 == 0 else 0.18)
        c.segment((X(mm), y0), (X(mm), y0 - t), color="ink", width=0.8 if mm % 10 == 0 else 0.4)
        if mm % 10 == 0:
            c.label((X(mm), y0 - 0.5), str(mm // 10), pos="below", size=size, gap=0.5)
    if unit_name:
        c.text((X(10 * hi_cm) + 0.3, y0 - 0.5), unit_name, pos="right", size="footnotesize", gap=1.0)
    return X


def dial(c, top: int, step: int, every: int, read: int, at=(0.0, 0.0), R=1.5, name=None, size="normalsize",
         sweep=300):
    """The dial of a kitchen scale from 0 to `top` grams, with a tick at each `step` grams and a number at each
    `every` grams (name(g) gives its TeX, else the grams). The pointer shows `read` grams. 0 is at the top and the
    numbers go clockwise over `sweep` degrees. Gives back the point of a mass on the rim."""
    assert top % step == 0 and every % step == 0 and 0 <= read <= top
    cx, cy = at

    def P(g, r):
        a = math.radians(90 - sweep * g / top)
        return (cx + r * math.cos(a), cy + r * math.sin(a))

    c.circle((cx, cy), R + 0.22, color="ink", width=1.1, fill=LIGHT)
    c.circle((cx, cy), R, color="ink", width=0.6, fill="white")
    for g in range(0, top + 1, step):
        long_ = g % every == 0
        c.segment(P(g, R), P(g, R - (0.28 if long_ else 0.15)), color="ink", width=0.8 if long_ else 0.45)
        if long_:
            c.label(P(g, R - 0.58), name(g) if name else str(g), pos="center", size=size, halo=True)
    c.path([(cx, cy), P(read, R - 0.1)], color="accent", width=1.6, arrow="->")
    c.circle((cx, cy), 0.08, color="accent", fill="accent")
    return P


def jug(c, cap: int, step: int, every: int, water: int, at=(0.0, 0.0), w=1.6, h=3.0, side="right", name=None,
        size="normalsize"):
    """A measuring jug that holds `cap` mL, with a mark at each `step` mL and a number at each `every` mL on one
    side (name(v) gives its TeX, else v mL), and water up to `water` mL. The marks sit at the height v / cap * h.
    A handle is on the other side. Gives back the map from mL to y."""
    assert cap % step == 0 and every % step == 0 and 0 <= water <= cap
    x0, y0 = at

    def Y(v):
        return y0 + h * v / cap

    if water:
        rect(c, x0, y0, x0 + w, Y(water), fill=WATER, width=0)
    c.path([(x0, Y(cap) + 0.25), (x0, y0), (x0 + w, y0), (x0 + w, Y(cap) + 0.25)], color="ink", width=1.1)
    hx = x0 if side == "right" else x0 + w
    s = -1 if side == "right" else 1
    c.path([(hx, Y(cap) - 0.2), (hx + s * 0.45, Y(cap) - 0.35), (hx + s * 0.45, y0 + 0.5 * h), (hx, y0 + 0.4 * h)],
           color="ink", width=1.6, smooth=True)
    mx = x0 + w if side == "right" else x0
    for v in range(step, cap + 1, step):
        long_ = v % every == 0
        t = 0.35 if long_ else 0.2
        c.segment((mx, Y(v)), (mx + s * t, Y(v)), color="ink", width=0.7 if long_ else 0.45)
        if long_:
            c.label((mx + 0.08 * (-s), Y(v)), name(v) if name else unit(v, "mL"),
                    pos="right" if side == "right" else "left", size=size, gap=1.0)
    return Y


def glass(c, x, y, w=0.6, h=0.9, part=1.0):
    """A glass with its bottom at (x, y), a little wider at the top, with water up to the part `part` of its height."""
    k = 0.08
    if part > 0:
        t = h * part
        c.polygon([(x, y), (x + w, y), (x + w + k * part, y + t), (x - k * part, y + t)], color=None, fill=WATER)
    c.path([(x - k, y + h), (x, y), (x + w, y), (x + w + k, y + h)], color="ink", width=LINE)


def bottle(c, x, y, w=0.8, h=2.0, text="", fill=WATER, size="normalsize"):
    """A bottle with its bottom at (x, y): a body, a shoulder, a neck and a cap, and a white label with `text`."""
    n = 0.3 * w
    body = 0.68 * h
    pts = [(x, y), (x + w, y), (x + w, y + body), (x + w / 2 + n / 2, y + 0.84 * h), (x + w / 2 + n / 2, y + 0.94 * h),
           (x + w / 2 - n / 2, y + 0.94 * h), (x + w / 2 - n / 2, y + 0.84 * h), (x, y + body)]
    c.polygon(pts, color="ink", width=LINE, fill=fill)
    rect(c, x + w / 2 - n / 2 - 0.03, y + 0.94 * h, x + w / 2 + n / 2 + 0.03, y + h, fill="ink", width=0)
    if text:
        rect(c, x + 0.08, y + 0.22 * h, x + w - 0.08, y + 0.5 * h, fill="white", width=THIN)
        c.label((x + w / 2, y + 0.36 * h), text, pos="center", size=size)


def sign(c, x, y, text, w=1.7, h=0.6, post=1.1, size="normalsize", arrow=True):
    """A road sign on a post that stands on (x, y): a board with `text` and, when arrow is True, a point to the
    right."""
    c.segment((x, y), (x, y + post), color="ink", width=1.6)
    x0, y0 = x - 0.35, y + post
    pts = [(x0, y0), (x0 + w, y0), (x0 + w + (0.3 if arrow else 0), y0 + h / 2), (x0 + w, y0 + h), (x0, y0 + h)]
    c.polygon(pts, color="ink", width=LINE, fill=LIGHT)
    c.label((x0 + w / 2, y0 + h / 2), text, pos="center", size=size)
