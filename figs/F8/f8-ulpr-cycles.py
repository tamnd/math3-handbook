"""F8, Chapter 3, fig:ulpr-cycles. Cycles with 4, 6, 9 and 13 vertices, and two-way infinite paths.

The program checks that in the cycle with n vertices the vertices at distance at most r from a point form a path when
2r + 1 < n, so that a sentence about a small piece cannot tell the cycle from a two-way infinite path.
"""

import math

from mhb.figlib import FULL, figure

SIZES = (4, 6, 9, 13)


def edges(n):
    return {frozenset((v, (v + 1) % n)) for v in range(n)}


for n in SIZES:
    E = edges(n)
    assert len(E) == n and all(sum(v in e for e in E) == 2 for v in range(n))
    for r in range(1, n):
        ball = {k % n for k in range(-r, r + 1)}
        inside = [e for e in E if e <= ball]
        if 2 * r + 1 < n:
            assert len(ball) == 2 * r + 1 and len(inside) == 2 * r      # a path
        else:
            assert len(ball) == n and len(inside) == n                  # the whole cycle

ALT = ("Left: four cycles in a row, with 4, 6, 9 and 13 vertices, drawn as regular polygons that grow, and then dots. "
       "Right, after a thin vertical line: four horizontal paths, one above the other. Each has seven vertices and "
       "goes on to the left and to the right with dots.")


@figure("f8-ulpr-cycles", size=(FULL * 0.95, 1.55), alt=ALT)
def cycles(c):
    x, side = 0.0, 0.46
    for n in SIZES:
        r = side / (2 * math.sin(math.pi / n))
        x += r
        pts = [(x + r * math.cos(math.pi / 2 + math.pi / n + 2 * math.pi * k / n),
                r * math.sin(math.pi / 2 + math.pi / n + 2 * math.pi * k / n)) for k in range(n)]
        c.polygon(pts, color="ink", width=0.8)
        for p in pts:
            c.point(p, r=1.7)
        c.label((x, -1.25), f"C_{{{n}}}", pos="center", size="footnotesize")
        x += r + 0.42
    c.label((x + 0.02, 0), r"\cdots", pos="center", size="small", color="muted")
    x += 0.5
    c.segment((x, -1.3), (x, 1.1), color="muted", width=0.6)
    x += 0.85
    for j in range(4):
        y = 0.9 - 0.55 * j
        c.segment((x - 0.27, y), (x + 6 * side + 0.27, y), color="accent", width=0.8)
        for k in range(7):
            c.point((x + k * side, y), r=1.7, color="accent")
        for e in (x - 0.52, x + 6 * side + 0.52):
            c.label((e, y), r"\cdots", pos="center", size="footnotesize", color="accent")
    c.label((x + 3 * side, -1.25), "G", pos="center", size="footnotesize", color="accent")
