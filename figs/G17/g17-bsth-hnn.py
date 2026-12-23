r"""G17, Chapter 6, fig:bsth-hnn.

Left: a space X with two closed curves, and a cylinder that joins them. Right: copies of X joined by strips, and the tree
with one vertex for each copy and one edge for each strip. In this example one strip comes from below and two go up.
"""

import math

from mhb.figlib import FULL, figure, tint


def ellipse(cx, cy, rx, ry, a0=0, a1=360, n=60):
    return [(cx + rx * math.cos(math.radians(a0 + (a1 - a0) * i / n)), cy + ry * math.sin(math.radians(a0 + (a1 - a0) * i / n)))
            for i in range(n + 1)]


# the tree: each vertex has one strip from below and two strips up
NODES, STRIPS = {}, []


def up(name, p, dx, scale, depth):
    NODES[name] = (p, scale)
    if depth == 0:
        return
    for s, sign in (("0", -1), ("1", 1)):
        q = (p[0] + sign * dx, p[1] + 1.25 * (0.55 + 0.45 * scale))
        STRIPS.append((name, name + s))
        up(name + s, q, dx * 0.48, scale * 0.72, depth - 1)


up("r", (0.0, -1.45), 1.0, 1.0, 2)
assert len(NODES) == 7 and len(STRIPS) == 6
assert all(sum(b == n for _, b in STRIPS) == (n != "r") for n in NODES)

ALT = ("Left: a grey body X. Two closed curves gamma and delta lie on it, and a bent tube joins them. The loop t runs from the "
       "body through the tube and back. Right: seven grey pieces, joined by strips that branch upward. A tree with a "
       "vertex in each piece and an edge along each strip is drawn over them.")


@figure("g17-bsth-hnn", size=(5.08, 2.6), panels=2, share=True, alt=ALT)
def hnn(a, b):
    a.view(-2.2, 2.2, -2.0, 2.0)
    b.view(-2.2, 2.2, -2.0, 2.0)
    base = -0.35
    a.path(ellipse(0, -0.85, 1.9, 0.95), color="ink", width=0.9, closed=True, fill=tint("ink", 0.88))
    r, w = 0.95, 0.32
    tube = [(-(r + w), base)] + ellipse(0, base + 0.25, r + w, 1.45, 180, 0) + [(r + w, base)]
    tube += [(r - w, base)] + ellipse(0, base + 0.25, r - w, 0.85, 0, 180) + [(-(r - w), base)]
    a.path(tube, color=None, closed=True, fill=tint("accent", 0.84))
    a.path([(-(r + w), base)] + ellipse(0, base + 0.25, r + w, 1.45, 180, 0) + [(r + w, base)], color="ink", width=0.9)
    a.path([(-(r - w), base)] + ellipse(0, base + 0.25, r - w, 0.85, 180, 0) + [(r - w, base)], color="ink", width=0.9)
    for s, name in ((-1, r"\gamma"), (1, r"\delta")):
        a.path(ellipse(s * r, base, w, 0.1), color="ink", width=1.3, closed=True, fill=tint("accent", 0.84))
        a.label((s * (r + w), base - 0.02), name, pos="right" if s > 0 else "left", gap=3)
    loop = [(r, base)] + ellipse(0, base + 0.25, r, 1.15, 0, 180)
    a.path(loop[: len(loop) // 2 + 3], color="accent", width=1.6, arrow="->")
    a.path(loop[len(loop) // 2:] + [(-r, base)], color="accent", width=1.6)
    a.path(ellipse(0, base, r, 0.75, 180, 360), color="accent", width=1.6)
    a.label((0, base + 1.4), "t", pos="below", color="accent", gap=5)
    a.label((0, -1.4), "X", pos="center")
    for p, q in STRIPS:
        (x0, y0), k0 = NODES[p]
        (x1, y1), k1 = NODES[q]
        d = 0.17 * k1 / 0.72
        b.path([(x0 - d, y0), (x1 - d, y1), (x1 + d, y1), (x0 + d, y0)], color="muted", width=0.6, closed=True,
               fill=tint("accent", 0.84))
    (x0, y0), _ = NODES["r"]
    for name, ((x, y), k) in NODES.items():
        b.path(ellipse(x, y, 0.62 * k, 0.27 * k), color="ink", width=0.8, closed=True, fill=tint("ink", 0.88))
    for p, q in STRIPS:
        b.path([NODES[p][0], NODES[q][0]], color="accent", width=1.6)
    for name, (p, k) in NODES.items():
        b.point(p, color="accent", r=2.0)
    b.label((0.62, y0), "X", pos="right", gap=4)
