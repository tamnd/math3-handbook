"""Helpers of S2, Chapter 10 (coins and notes). It has no figure of its own; the kit of the volume is s2kit.

    width      the width of one coin or note on the page
    money_row  coins and notes in a row from x, centred on y; notes for 20, 50 and 100, coins for the rest
    tag        a price tag with a hole and a number, centred at p
    toy_car    a toy car standing on y: a body, a roof and two wheels
"""

from __future__ import annotations

from mhb.figlib import tint

from s2kit import COIN_SIZE, FILL, LINE, THIN, coin, note

NOTE_W, NOTE_H = 1.5, 0.72


def width(v: int) -> float:
    """The width of the coin or the note of the value v."""
    return NOTE_W if v >= 20 else COIN_SIZE.get(v, 1.0)


def money_row(c, values, x: float, y: float, gap: float = 0.14, size: str = "large") -> list[float]:
    """Coins and notes of the given values in a row that starts at x, centred on y. Gives back the centre x of
    each piece, so that a figure can write a running total under each one."""
    xs = []
    for v in values:
        w = width(v)
        cx = x + w / 2
        if v >= 20:
            note(c, (cx, y), v, w=NOTE_W, h=NOTE_H, size="large")
        else:
            coin(c, (cx, y), v, size=size)
        xs.append(cx)
        x += w + gap
    return xs


def tag(c, p, text: str, w: float = 1.0, h: float = 0.55, size: str = "large"):
    """A price tag centred at p: a card with a pointed left end and a hole, and the price on it."""
    x, y = p
    a = 0.22
    c.polygon([(x - w / 2, y), (x - w / 2 + a, y + h / 2), (x + w / 2, y + h / 2), (x + w / 2, y - h / 2),
               (x - w / 2 + a, y - h / 2)], color="ink", width=LINE, fill="white")
    c.circle((x - w / 2 + a, y), 0.06, color="ink", width=THIN, fill="white")
    c.label((x + a / 2, y), text, pos="center", size=size, math=False)


def toy_car(c, x: float, y: float, s: float = 1.0):
    """A toy car of length 2 s standing on y, from x to x + 2 s."""
    r = 0.22 * s
    c.polygon([(x, y + r), (x + 2 * s, y + r), (x + 2 * s, y + 0.62 * s), (x, y + 0.62 * s)], color="ink",
              width=LINE, fill=tint("accent", 0.6))
    c.polygon([(x + 0.45 * s, y + 0.62 * s), (x + 0.7 * s, y + 0.98 * s), (x + 1.35 * s, y + 0.98 * s),
               (x + 1.6 * s, y + 0.62 * s)], color="ink", width=LINE, fill="white")
    c.segment((x + s, y + 0.62 * s), (x + s, y + 0.98 * s), color="ink", width=THIN)
    for cx in (x + 0.45 * s, x + 1.55 * s):
        c.circle((cx, y + r), r, color="ink", width=LINE, fill=FILL)
        c.circle((cx, y + r), 0.35 * r, color="ink", width=THIN, fill="white")
