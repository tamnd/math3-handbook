"""N20, Chapter 6, fig:fper-opening. The unit disc and two unions of pixels with the centers in the disc.

The center of the disc is a corner of the grid. The program builds the staircase of the boundary for h = 1/4 and h = 1/8, and checks
that its length is 8, that the areas are 52 h^2 and 208 h^2, and that no pixel is farther than h/sqrt(2) from the disc.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure, tint


def columns(h):
    """The columns of black pixels as (x0, x1, half height)."""
    m, out = round(1 / h), []
    for i in range(-m, m):
        k = sum(1 for j in range(m) if math.hypot((i + 0.5) * h, (j + 0.5) * h) < 1)
        if k:
            out.append((i * h, (i + 1) * h, k * h))
    return out


def outline(h):
    top = [p for a, b, t in columns(h) for p in ((a, t), (b, t))]
    low = [(x, -y) for x, y in reversed(top)]
    return np.array(top + low)


DATA = []
for h, count in ((1 / 4, 52), (1 / 8, 208)):
    pts = outline(h)
    closed = np.vstack([pts, pts[:1]])
    length = np.abs(np.diff(closed, axis=0)).sum()
    area = sum((b - a) * 2 * t for a, b, t in columns(h))
    assert abs(length - 8) < 1e-12 and abs(area - count * h * h) < 1e-12
    assert all(abs(np.linalg.norm(p) - 1) <= h / math.sqrt(2) + 1e-12 for p in pts)
    DATA.append((h, pts))
assert abs(8 / (2 * math.pi) - 1.273) < 5e-4
ALT = ("Three panels. In (a) a disc with the radius 1. In (b) the union of 52 square pixels with the side 1/4 covers nearly the same "
       "disc and has a boundary with steps. In (c) the 208 pixels have the side 1/8, and the steps are smaller.")


@figure("n20-fper-opening", size=(FULL * 0.95, 1.95), panels=3, share=True, alt=ALT)
def draw(a, b, c):
    a.circle((0, 0), 1, color="accent", width=1.4, fill=tint("accent", 0.85))
    a.segment((0, 0), (1, 0), color="ink", width=0.6)
    a.point((0, 0))
    a.label((0.5, 0), "1", pos="above")
    a.caption = r"length $2\pi$"
    for panel, (h, pts), name in zip((b, c), DATA, (r"\tfrac14", r"\tfrac18")):
        panel.path(pts, closed=True, color=None, width=0, fill=tint("accent", 0.85), layer=1)
        for x0, x1, t in columns(h):
            panel.segment((x0, -t), (x0, t), color="light", width=0.4)
            panel.segment((-t, x0), (t, x0), color="light", width=0.4)
        panel.circle((0, 0), 1, color="muted", width=0.6)
        panel.path(pts, closed=True, color="accent", width=1.4)
        panel.caption = rf"$h = {name}$, length $8$"
