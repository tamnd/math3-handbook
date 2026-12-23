r"""G17, Chapter 6, fig:bsth-surface.

Two copies of the closed surface of genus 2. The outline is an oval of Cassini, |z - c| |z + c| = k^2, with c < k.
"""

import math

from mhb.figlib import FULL, figure, tint

C, K = 1.4, 1.55
NECK = math.sqrt(K * K - C * C)


def oval(t):
    r2 = C * C * math.cos(2 * t) + math.sqrt(K**4 - (C * C * math.sin(2 * t)) ** 2)
    r = math.sqrt(r2)
    return (r * math.cos(t), r * math.sin(t))


OUTLINE = [oval(2 * math.pi * i / 240) for i in range(240)]
RIGHT = [p for p in (oval(-math.pi / 2 + math.pi * i / 120) for i in range(121))]
LEFT = [(-x, y) for x, y in RIGHT]
assert all(abs(math.dist(p, (C, 0)) * math.dist(p, (-C, 0)) - K * K) < 1e-9 for p in OUTLINE)
HOLE = 1.25


def arc(cx, cy, rx, ry, a0, a1, n=40):
    return [(cx + rx * math.cos(math.radians(a0 + (a1 - a0) * i / n)), cy + ry * math.sin(math.radians(a0 + (a1 - a0) * i / n)))
            for i in range(n + 1)]


ALT = ("Two pictures of a closed surface with two holes. Left: the closed curve gamma runs around the narrow part between the "
       "holes, and the two sides have different shades. Right: the closed curve a runs around the ring at the left hole.")


def handles(c):
    for s in (-1, 1):
        lens = arc(s * HOLE, -0.17, 0.42, 0.34, 24, 156) + arc(s * HOLE, 0.2, 0.46, 0.3, 200, 340)
        c.path(lens, color=None, closed=True, fill="white")
        c.path(arc(s * HOLE, 0.2, 0.52, 0.34, 192, 348), color="ink", width=0.9)
        c.path(arc(s * HOLE, -0.17, 0.42, 0.34, 24, 156), color="ink", width=0.9)


@figure("g17-bsth-surface", size=(4.8, 1.5), panels=2, share=True, alt=ALT)
def surface(a, b):
    for canvas in (a, b):
        canvas.view(-2.25, 2.25, -1.05, 1.05)
    a.path(LEFT, color=None, closed=True, fill=tint("accent", 0.82))
    a.path(RIGHT, color=None, closed=True, fill=tint("ink", 0.9))
    b.path(OUTLINE, color=None, closed=True, fill=tint("ink", 0.9))
    for canvas in (a, b):
        canvas.path(OUTLINE, color="ink", width=0.9, closed=True)
        handles(canvas)
    a.path(arc(0, 0, 0.16, NECK, 90, 270), color="accent", width=1.5)
    a.path(arc(0, 0, 0.16, NECK, -90, 90), color="accent", width=1.1, dash="dashed")
    a.label((0, NECK), r"\gamma", pos="above", color="accent", gap=3)
    low = min(y for x, y in OUTLINE if abs(x + HOLE) < 0.03)
    top = 0.2 - 0.34
    mid, half = (low + top) / 2, (top - low) / 2
    b.path(arc(-HOLE, mid, 0.12, half, 90, 270), color="accent", width=1.5)
    b.path(arc(-HOLE, mid, 0.12, half, -90, 90), color="accent", width=1.1, dash="dashed")
    b.label((-HOLE, low), "a", pos="below", color="accent", gap=3)
