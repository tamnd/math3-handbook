"""F10, Chapter 10, fig:clto-generic. The universal property of the classifying topos.

The classifying topos Set[T] at the top holds the generic model G_T. Below it are three toposes, Set, the sheaves on
a space X and the continuous G-sets B G, each with a model M. From each one, one geometric morphism f goes up to
Set[T], with f^* G_T = M. The program checks that each arrow ends on the boundary of the top box, and that each
label keeps a distance from every arrow.
"""

import math

from mhb.figlib import FULL, figure

TOP = (0.0, 1.6, 1.3, 0.3)                       # centre x, centre y, half width, half height of the top box
BOTTOM = [(-2.6, "\\mathsf{Set}"), (0.0, "\\mathsf{Sh}(X)"), (2.6, "\\mathsf{B} G")]
BY, BW, BH = 0.0, 0.75, 0.3


def on_box(p, box):
    cx, cy, hw, hh = box
    inside = abs(p[0] - cx) <= hw + 1e-9 and abs(p[1] - cy) <= hh + 1e-9
    edge = abs(abs(p[0] - cx) - hw) < 1e-6 or abs(abs(p[1] - cy) - hh) < 1e-6
    return inside and edge


def to_box(p, box):
    """The point where the segment from p to the centre of the box meets its boundary."""
    cx, cy, hw, hh = box
    dx, dy = cx - p[0], cy - p[1]
    tx = 1 - hw / abs(dx) if abs(dx) > hw else -math.inf     # from here on the segment is inside the strip of x
    t = max(tx, 1 - hh / abs(dy))
    return (p[0] + t * dx, p[1] + t * dy)


def dist(p, a, b):
    ax, ay = a
    bx, by = b
    px, py = p
    L = (bx - ax) ** 2 + (by - ay) ** 2
    s = max(0.0, min(1.0, ((px - ax) * (bx - ax) + (py - ay) * (by - ay)) / L))
    return math.hypot(px - ax - s * (bx - ax), py - ay - s * (by - ay))


ARROWS = []
for x, _ in BOTTOM:
    start = (x * 0.75, BY + BH)
    end = to_box(start, TOP)
    ARROWS.append((start, end))
    assert on_box(end, TOP)
LABELS = [((s[0] + e[0]) / 2 + (0.45 if s[0] >= 0 else -0.45), (s[1] + e[1]) / 2) for s, e in ARROWS]
LABELS[1] = (0.28, (ARROWS[1][0][1] + ARROWS[1][1][1]) / 2)
for p in LABELS:
    assert min(dist(p, s, e) for s, e in ARROWS) > 0.2

ALT = ("A wide box at the top holds Set of T with the generic model G T. Three boxes below hold Set, sheaves on X and "
       "B G, each with a model M. From each lower box an arrow f goes up to the top box. A note says that f star of "
       "G T is M.")


@figure("f10-clto-generic", size=(FULL * 0.85, 1.9), alt=ALT)
def generic(c):
    c.view(-3.6, 3.6, -0.55, 2.05)
    cx, cy, hw, hh = TOP
    c.rounded_rect(cx - hw, cy - hh, cx + hw, cy + hh, 0.1, color="accent", width=0.8)
    c.label((cx - 0.35, cy), "\\mathsf{Set}[\\mathbb{T}]", pos="center", size="small")
    c.label((cx + 0.65, cy), "G_{\\mathbb{T}}", pos="center", size="small", color="accent")
    for x, name in BOTTOM:
        c.rounded_rect(x - BW, BY - BH, x + BW, BY + BH, 0.1, color="ink", width=0.6)
        c.label((x - 0.2, BY), name, pos="center", size="small")
        c.label((x + 0.45, BY), "M", pos="center", size="small", color="accent")
    for (s, e), p in zip(ARROWS, LABELS):
        c.arrow(s, e, color="ink")
        c.label(p, "f", pos="center", size="footnotesize")
    c.label((0.0, -0.45), "f^\\ast G_{\\mathbb{T}} \\cong M", pos="center", size="footnotesize", color="accent")
