"""Kit for S9 Chapter 7 (percent change): a bar that shows a quantity before and after a change, drawn to scale."""

from __future__ import annotations

from fractions import Fraction

from mhb.figlib import tint
from _s9 import nf

H = 0.6


def change_bar(c, y: float, base: float, new: float, unit: float, value_base=None, value_new=None, name: str = "",
               pct_base: str | None = None, pct_new: str | None = None, show_base: bool = True):
    """A bar at the height y for a quantity that goes from `base` to `new` (both in percent of the original, so
    base is often 100). The part up to min(base, new) is grey; a growth is a tint of the accent; a fall is a dashed
    box that is cut away. The percents are over the ends and the values under them; unit is the length of 1 %."""
    lo, hi = min(base, new), max(base, new)
    xl, xh = lo * unit, hi * unit
    c.polygon([(0, y), (xl, y), (xl, y + H), (0, y + H)], color="ink", width=0.8, fill=tint("muted", 0.8))
    if new > base:
        c.polygon([(xl, y), (xh, y), (xh, y + H), (xl, y + H)], color="ink", width=0.8, fill=tint("accent", 0.6))
    elif new < base:
        c.polygon([(xl, y), (xh, y), (xh, y + H), (xl, y + H)], color="ink", width=0.8, dash="dashed", fill="white")
    if name:
        c.text((-0.25, y + H / 2), name, pos="left", size="normalsize")
    ends = [(new, pct_new, value_new)]
    if show_base and base != new:
        ends.append((base, pct_base, value_base))
    for p, pl, vl in ends:
        x = p * unit
        c.label((x, y + H), pl if pl is not None else f"{nf(Fraction(p).limit_denominator(1000))}\\,\\%",
                pos="above", gap=2.5, size="small")
        if vl is not None:
            c.label((x, y), vl, pos="below", gap=2.5, size="small")
