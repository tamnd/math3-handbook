"""Helpers of S2 Chapter 5 (Subtracting by breaking a ten). No figure of its own.

The kit s2kit.blocks() draws base ten blocks; boxes() gives the places of the same blocks, with the same layout, so
that a figure can cross out the blocks that are taken away with cross().
"""

from __future__ import annotations


def boxes(hundreds: int = 0, tens: int = 0, ones: int = 0, at=(0.0, 0.0), u: float = 0.16, gap: float = 0.28,
          ones_col: int = 5) -> dict[str, list[tuple[float, float, float, float]]]:
    """The boxes (x0, y0, x1, y1) of the flats, the rods and the ones that s2kit.blocks() draws with the same
    arguments, in the same order."""
    x, y = at
    out = {"flats": [], "rods": [], "ones": []}
    for _ in range(hundreds):
        out["flats"].append((x, y, x + 10 * u, y + 10 * u))
        x += 10 * u + gap
    for _ in range(tens):
        out["rods"].append((x, y, x + u, y + 10 * u))
        x += u + gap * 0.55
    if tens:
        x += gap * 0.45
    step = u + 0.05
    for i in range(ones):
        col, r = divmod(i, ones_col)
        out["ones"].append((x + col * step, y + r * step, x + col * step + u, y + r * step + u))
    return out


def cross(c, box, width: float = 1.0, pad: float = 0.0):
    """A cross over a block that is taken away, in the accent, corner to corner."""
    x0, y0, x1, y1 = box
    c.segment((x0 - pad, y0 - pad), (x1 + pad, y1 + pad), color="accent", width=width)
    c.segment((x0 - pad, y1 + pad), (x1 + pad, y0 - pad), color="accent", width=width)
