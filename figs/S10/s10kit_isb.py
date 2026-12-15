"""Kit for S10 Chapter 4 (subtracting integers): a group of counters in two rows, some of them crossed out
because they are taken away, and a row label."""

from __future__ import annotations

from _s10 import counter


def cross(c, p, r: float = 0.22):
    """A cross over the counter at p: this counter is taken away."""
    x, y = p
    d = r * 1.25
    c.path([(x - d, y - d), (x + d, y + d)], color="ink", width=1.1)
    c.path([(x - d, y + d), (x + d, y - d)], color="ink", width=1.1)


def group(c, pos: int, neg: int, at=(0, 0), step: float = 0.5, r: float = 0.19, take_pos: int = 0,
          take_neg: int = 0):
    """pos positive counters in a top row and neg negative counters in a row under them, from the point at. The
    first take_pos positive and take_neg negative counters are crossed out. Gives back the value of the counters
    that are left."""
    x0, y0 = at
    assert take_pos <= pos and take_neg <= neg
    for i in range(pos):
        p = (x0 + i * step, y0)
        counter(c, p, +1, r)
        if i < take_pos:
            cross(c, p, r)
    for i in range(neg):
        p = (x0 + i * step, y0 - step)
        counter(c, p, -1, r)
        if i < take_neg:
            cross(c, p, r)
    return (pos - take_pos) - (neg - take_neg)


def tag(c, p, text: str, size: str = "footnotesize"):
    """A label in words at the left end of a row, such as (a)."""
    c.text(p, text, pos="left", size=size)
