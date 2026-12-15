"""Helpers of S2, Chapter 3 (adding in your head). It has no figure of its own; the kit of the volume is s2kit.

    open_hops      an open number line with the stops of a sum or a difference, and a hop from each stop to the next
    place_of       the places of stops on an open line, in proportion to their values
"""

from __future__ import annotations

from s2kit import THIN, check, hop, open_line


def place_of(values, width: float, gap: float = 1.3) -> list[float]:
    """The x of each value, so that the smallest is at 0 and the greatest at `width`. The hops between the values
    are in proportion, but none is shorter than `gap`: an open line need not be to scale, and short hops need room
    for their numbers. A longer hop stays longer."""
    d = [b - a for a, b in zip(values, values[1:])]
    n = len(d)
    small = set()
    for _ in range(n + 1):
        big = sum(abs(x) for i, x in enumerate(d) if i not in small)
        k = (width - gap * len(small)) / big
        new = {i for i, x in enumerate(d) if abs(x) * k < gap}
        if new <= small:
            break
        small |= new
    lens = [gap if i in small else abs(x) * k for i, x in enumerate(d)]
    xs = [0.0]
    for i, x in enumerate(d):
        xs.append(xs[-1] + (lens[i] if x > 0 else -lens[i]))
    lo = min(xs)
    return [x - lo for x in xs]


def open_hops(c, stops, xs, y: float = 0.0, names=None, below=None, boxes=(), heights=None,
              size: str = "normalsize"):
    """An open number line through the stops (their values in order) at the places xs. Each stop has a short mark
    and its name under the line (the value, or names[i]); a name in `boxes` is drawn in a dashed box, as a number
    to find. A hop goes from each stop to the next, above the line (or below it when below[i] is True), with the
    label +d or -d; the code checks each label against the values."""
    n = len(stops)
    names = names or [str(v) for v in stops]
    below = below or [False] * (n - 1)
    heights = heights or [None] * (n - 1)
    open_line(c, min(xs) - 0.7, max(xs) + 0.7, y)
    for i, (v, x) in enumerate(zip(stops, xs)):
        c.segment((x, y - 0.15), (x, y + 0.15), color="ink", width=0.8)
        ly = y - 0.2 if not any(below) else y - 0.2 - 0.75
        if i in boxes:
            c.rounded_rect(x - 0.36, ly - 0.62, x + 0.36, ly - 0.02, 0.05, color="muted", width=THIN,
                           dash="densely dashed")
        c.label((x, ly), names[i], pos="below", size=size, gap=1.5)
    for i in range(n - 1):
        d = stops[i + 1] - stops[i]
        text = f"+{d}" if d > 0 else f"-{-d}"
        check(f"hop {i}", stops[i] + d, stops[i + 1])
        xa, xb = xs[i], xs[i + 1]
        s = 1 if xb > xa else -1
        hop(c, xa + 0.06 * s, xb - 0.06 * s, y, text, height=heights[i], below=below[i], size=size)
