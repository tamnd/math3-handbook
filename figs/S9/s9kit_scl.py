"""Kit for S9 Chapter 10 (scale drawings): a rectangle with its two lengths written on it, a scale bar with
alternate filled parts, and a cube drawn in an oblique view with a grid of small cubes on its faces."""

from __future__ import annotations

from mhb.figlib import tint


def rect(c, x0: float, y0: float, w: float, h: float, wlabel: str = "", hlabel: str = "", fill=None,
         color: str = "ink", width: float = 0.8, dash: str = "solid", size: str = "small"):
    """The rectangle with the lower left corner (x0, y0). wlabel is written under the bottom side, hlabel to the
    left of the left side. Both are words, not math."""
    c.polygon([(x0, y0), (x0 + w, y0), (x0 + w, y0 + h), (x0, y0 + h)], fill=fill, color=color, width=width,
              dash=dash)
    if wlabel:
        c.text((x0 + w / 2, y0 - 0.12), wlabel, pos="below", size=size, color=color)
    if hlabel:
        c.text((x0 - 0.12, y0 + h / 2), hlabel, pos="left", size=size, color=color)


def scale_bar(c, at, step: float, marks, h: float = 0.22, size: str = "footnotesize", unit_label: str = ""):
    """A scale bar from the point `at`: len(marks) - 1 parts of the length `step`, filled in turn, with the word
    marks[i] under the end of each part."""
    x0, y0 = at
    for i in range(len(marks) - 1):
        fill = tint("accent", 0.35) if i % 2 == 0 else "white"
        c.polygon([(x0 + i * step, y0), (x0 + (i + 1) * step, y0), (x0 + (i + 1) * step, y0 + h),
                   (x0 + i * step, y0 + h)], fill=fill, color="ink", width=0.6)
    for i, m in enumerate(marks):
        if m:
            c.text((x0 + i * step, y0 - 0.08), m, pos="below", size=size)
    if unit_label:
        c.text((x0 + (len(marks) - 1) * step + 0.25, y0 + h / 2), unit_label, pos="right", size=size)


def cube(c, at, s: float, n: int = 1, depth: float = 0.45, fill=None):
    """A cube of side s with its front lower left corner at `at`, in an oblique view: the depth goes up and to the
    right at 45 degrees, shortened by `depth`. Each face shows an n by n grid of small squares."""
    x0, y0 = at
    d = s * depth * 0.7071
    front = [(x0, y0), (x0 + s, y0), (x0 + s, y0 + s), (x0, y0 + s)]
    top = [(x0, y0 + s), (x0 + s, y0 + s), (x0 + s + d, y0 + s + d), (x0 + d, y0 + s + d)]
    side = [(x0 + s, y0), (x0 + s + d, y0 + d), (x0 + s + d, y0 + s + d), (x0 + s, y0 + s)]
    f = fill or tint("accent", 0.75)
    c.polygon(front, fill=f, color="ink", width=0.8)
    c.polygon(top, fill=tint("accent", 0.88), color="ink", width=0.8)
    c.polygon(side, fill=tint("accent", 0.6), color="ink", width=0.8)
    for i in range(1, n):
        t = s * i / n
        e = d * i / n
        c.path([(x0 + t, y0), (x0 + t, y0 + s)], color="ink", width=0.4)
        c.path([(x0, y0 + t), (x0 + s, y0 + t)], color="ink", width=0.4)
        c.path([(x0 + t, y0 + s), (x0 + t + d, y0 + s + d)], color="ink", width=0.4)
        c.path([(x0 + e, y0 + s + e), (x0 + s + e, y0 + s + e)], color="ink", width=0.4)
        c.path([(x0 + s + e, y0 + e), (x0 + s + e, y0 + s + e)], color="ink", width=0.4)
        c.path([(x0 + s, y0 + t), (x0 + s + d, y0 + t + d)], color="ink", width=0.4)
