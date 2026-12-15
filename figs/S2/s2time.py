"""Helpers of S2, Chapter 11 (what time is it?). It has no figure of its own; the kit of the volume is s2kit.

    fives    the minutes 5, 10, ..., 55 in small accent numbers outside a clock face
    digital  a digital clock: a dark frame with the time in it, centred at p
    week     a strip of seven day boxes with short names, one of them filled
"""

from __future__ import annotations

import math

from mhb.figlib import tint

from s2kit import FILL, LINE, THIN

DAYS = ("Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun")


def fives(c, at=(0.0, 0.0), r: float = 1.3, size: str = "footnotesize", upto: int = 55):
    """The minutes 5, 10, ..., upto outside the clock of radius r at `at`, in the accent: the count of the minute
    hand in fives."""
    x, y = at
    for k in range(1, upto // 5 + 1):
        a = math.pi / 2 - k * math.pi / 6
        c.label((x + 1.2 * r * math.cos(a), y + 1.2 * r * math.sin(a)), str(5 * k), pos="center", size=size,
                color="accent", math=False)


def digital(c, p, text: str, w: float = 1.7, h: float = 0.75, size: str = "Large"):
    """A digital clock centred at p: a frame with a light screen, and the time such as 3:20 on it."""
    x, y = p
    c.rounded_rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, 0.12, color="ink", width=LINE,
                   fill=tint("accent", 0.35))
    c.rounded_rect(x - w / 2 + 0.1, y - h / 2 + 0.1, x + w / 2 - 0.1, y + h / 2 - 0.1, 0.06, color="ink",
                   width=THIN, fill="white")
    c.label((x, y), text, pos="center", size=size, math=False)


def week(c, x: float, y: float, mark: int | None = None, start: int = 0, n: int = 7, w: float = 0.9, h: float = 0.6,
         size: str = "normalsize") -> list[float]:
    """A strip of n day boxes from (x, y), with the short day names from DAYS[start] on. The box `mark` (counted
    from 0) is filled. Gives back the centre x of each box."""
    xs = []
    for i in range(n):
        x0 = x + i * w
        fill = FILL if mark == i else "white"
        c.polygon([(x0, y), (x0 + w, y), (x0 + w, y + h), (x0, y + h)], color="ink", width=LINE, fill=fill)
        c.label((x0 + w / 2, y + h / 2), DAYS[(start + i) % 7], pos="center", size=size, math=False)
        xs.append(x0 + w / 2)
    return xs
