"""Kit for S10 Chapter 1 (below zero): a vertical number line, as on a thermometer, a wall of floors or a depth
gauge, with a light tint along its negative part."""

from __future__ import annotations

from mhb.figlib import tint

from _s10 import NEG, nf


def vline(c, lo: int, hi: int, unit: float = 0.3, x: float = 0.0, step: int = 1, every: int = 1, side: str = "left",
          size: str = "footnotesize", shade: bool = True, over: float = 0.3, labels=None):
    """A vertical number line at x from lo to hi, the number v at y = v * unit, a tick at each step and a number at
    every `every`-th tick on the given side. Gives back the function that turns a number into its y."""
    Y = lambda v: float(v) * unit
    if shade and lo < 0:
        c.polygon([(x - 0.09, Y(lo) - over), (x + 0.09, Y(lo) - over), (x + 0.09, Y(min(0, hi))),
                   (x - 0.09, Y(min(0, hi)))], fill=tint("accent", NEG), color=tint("accent", NEG), width=0.1)
    c.path([(x, Y(lo) - over), (x, Y(hi) + over)], color="ink", width=0.7, arrow="<->")
    sx = -1 if side == "left" else 1
    k = 0
    for v in range(lo, hi + 1, step):
        c.path([(x - 0.08, Y(v)), (x + 0.08, Y(v))], color="ink", width=0.9 if v == 0 else 0.6)
        if k % every == 0:
            lab = labels.get(v, nf(v)) if isinstance(labels, dict) else nf(v)
            if lab:
                c.label((x + sx * 0.12, Y(v)), lab, pos="left" if sx < 0 else "right", size=size, gap=1.5)
        k += 1
    return Y


def vmove(c, Y, x: float, start, end, label: str = "", side: str = "right", color: str = "accent",
          bulge: float = 0.35):
    """A change from start to end along a vertical line at x: a bowed arrow beside the line, dashed when it goes
    down, with its label beside it."""
    sx = 1 if side == "right" else -1
    ya, yb = Y(start), Y(end)
    pts = [(x + sx * (0.12 + bulge * 4 * t * (1 - t)), ya + (yb - ya) * t) for t in [k / 30 for k in range(31)]]
    c.path(pts, color=color, width=1.0, arrow="->", dash="dashed" if end < start else "solid")
    if label:
        c.label((x + sx * (0.14 + bulge), (ya + yb) / 2), label, pos="right" if sx > 0 else "left", color=color,
                size="small", gap=1.5)
