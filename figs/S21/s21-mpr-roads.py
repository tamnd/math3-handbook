"""S21, Chapter 1, fig:mpr-roads. Three roads from A to B, two roads from B to C, and two direct roads from A to C.
The routes from A to C are 3 * 2 + 2 = 8."""

import math

from mhb.figlib import FULL, figure

A, B, C = (0.0, 0.0), (2.4, 1.1), (4.8, 0.0)


def bend(p, q, h, n=40):
    """A road from p to q that bulges by h to the left of the direction p to q."""
    dx, dy = q[0] - p[0], q[1] - p[1]
    L = math.hypot(dx, dy)
    nx, ny = -dy / L, dx / L
    return [(p[0] + dx * t + nx * h * math.sin(math.pi * t), p[1] + dy * t + ny * h * math.sin(math.pi * t))
            for t in (i / n for i in range(n + 1))]


@figure("s21-mpr-roads", size=(FULL * 0.8, 1.8), alt="Three towns A, B and C. A is on the left, C on the right, and B above between them. Three roads join A and B, two roads join B and C, and two long roads below join A and C directly.")
def roads(c):
    ab, bc, ac = [0.35, 0.0, -0.35], [0.25, -0.25], [-0.45, -0.85]
    assert len(ab) * len(bc) + len(ac) == 8
    for h in ab:
        c.path(bend(A, B, h), color="accent", width=0.9)
    for h in bc:
        c.path(bend(B, C, h), color="accent", width=0.9)
    for h in ac:
        c.path(bend(A, C, h), color="ink", width=0.9)
    for p, name, pos in ((A, "A", "left"), (B, "B", "above"), (C, "C", "right")):
        c.point(p, r=2.4)
        c.label(p, name, pos=pos, gap=3)
