"""A5, Chapter 5, fig:ffld-f9. The nine elements of F_9 = F_3[i], with i^2 = -1, and the powers of 1 + i.

The element a + bi sits at column a and row b, for a, b in {0, 1, 2}. The powers (1 + i)^k for k = 0, ..., 7 are
1, 1 + i, 2i, 1 + 2i, 2, 2 + 2i, i, 2 + i, and (1 + i)^8 = 1. So 1 + i has order 8 and generates F_9^x; the arrows
go from (1 + i)^k to (1 + i)^(k + 1). The right panel lists the powers. The program multiplies in F_3[i] and checks
the list, (1 + i)^2 = 2i, (1 + i)^4 = 2 = -1 and that the eight powers are the eight nonzero elements.
"""

import math

from mhb.figlib import figure


def mul(u, v):
    (a, b), (c, d) = u, v
    return ((a * c - b * d) % 3, (a * d + b * c) % 3)


POW = [(1, 0)]
for _ in range(8):
    POW.append(mul(POW[-1], (1, 1)))
assert POW[8] == (1, 0) and POW[2] == (0, 2) and POW[4] == (2, 0)
assert POW[:8] == [(1, 0), (1, 1), (0, 2), (1, 2), (2, 0), (2, 2), (0, 1), (2, 1)]
assert sorted(POW[:8]) == sorted((a, b) for a in range(3) for b in range(3) if (a, b) != (0, 0))
assert all(POW[k] != (1, 0) for k in range(1, 8))  # the order is 8, not less


def name(e):
    a, b = e
    if b == 0:
        return str(a)
    im = "i" if b == 1 else "2i"
    return im if a == 0 else f"{a} + {im}"


ALT = ("Left: a 3 by 3 grid of dots, the elements a plus b i of F 9, with a along the bottom and b up the side. "
       "The dot 0 is hollow. Curved arrows join the powers of 1 plus i in order: 1, 1 plus i, 2 i, 1 plus 2 i, 2, "
       "2 plus 2 i, i, 2 plus i and back to 1, so they pass through all eight nonzero elements. Each dot carries the "
       "exponent k. Right: a list of the eight powers, k from 0 to 7.")


def bent(c, p, q, bend=0.22, shrink=0.17):
    (x0, y0), (x1, y1) = p, q
    dx, dy = x1 - x0, y1 - y0
    L = math.hypot(dx, dy)
    nx, ny = -dy / L, dx / L
    pts = []
    for t in [shrink / L + (1 - 2 * shrink / L) * s / 20 for s in range(21)]:
        h = 4 * bend * t * (1 - t)
        pts.append((x0 + t * dx + h * nx, y0 + t * dy + h * ny))
    c.path(pts, color="accent", width=0.8, arrow="->", smooth=True)


# The arrow from 2 + i to 1 bends down (0.35) so that it leaves below the label 2 + i, not through it.
BEND = [-0.22, 0.22, 0.22, -0.3, -0.4, 0.22, 0.42, 0.35]
# The label 2 + 2i sits above left: below left, the arrow to i started on it.
NAMEPOS = {(2, 2): 135}
# The exponents 0 and 4 sit below right: above right, the arrows to 1 + i and 2 + 2i leave through them.
EXPPOS = {0: 315, 4: 315}


@figure("a5-ffld-f9", size=(5.3, 2.9), panels=2, share=False, ratios=(1.25, 1), alt=ALT)
def f9(a, b):
    S = 1.3
    for x in range(3):
        a.label((x * S, -0.45), str(x), pos="center", size="footnotesize", color="muted")
        a.label((-0.55, x * S), str(x), pos="center", size="footnotesize", color="muted")
    a.label((1 * S, -0.85), "a", pos="center", size="footnotesize", color="muted")
    a.label((-0.95, 1 * S), "b", pos="center", size="footnotesize", color="muted")
    for k in range(8):
        p, q = POW[k], POW[k + 1]
        bent(a, (p[0] * S, p[1] * S), (q[0] * S, q[1] * S), bend=BEND[k])
    a.point((0, 0), hollow=True)
    a.label((0, 0), "0", pos=225, size="footnotesize")
    for k in range(8):
        x, y = POW[k][0] * S, POW[k][1] * S
        a.point((x, y), color="ink")
        a.label((x, y), name(POW[k]), pos=NAMEPOS.get(POW[k], 225), size="footnotesize")
        a.label((x, y), str(k), pos=EXPPOS.get(k, 45), size="footnotesize", color="accent")
    a.view(-1.15, 3.1, -1.05, 3.05)
    for k in range(8):
        y = 3.6 - 0.5 * k
        b.label((0, y), f"(1 + i)^{k}", pos="right", size="footnotesize")
        b.label((1.25, y), "=", pos="center", size="footnotesize")
        b.label((1.45, y), name(POW[k]), pos="right", size="footnotesize")
    b.label((0, -0.4), r"(1 + i)^8 = 1", pos="right", size="footnotesize", color="accent")
    b.view(-0.1, 2.6, -0.7, 3.9)
