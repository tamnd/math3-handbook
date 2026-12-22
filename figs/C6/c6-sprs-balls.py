"""C6, Chapter 9, fig:sprs-balls. The smallest balls of three norms that touch the line x_1 + 2 x_2 = 2.

Least 1-norm: 1 at (0, 1). Least Euclidean norm: 2/sqrt 5 at (0.4, 0.8). Least max norm: 2/3 at (2/3, 2/3). The program
checks the three minima on a fine grid of the line. Only the first point has an entry 0.
"""

import math

from mhb.figlib import FULL, figure

NORMS = (("1", lambda p: abs(p[0]) + abs(p[1]), (0, 1), 1.0),
         ("2", lambda p: math.hypot(*p), (0.4, 0.8), 2 / math.sqrt(5)),
         (r"\infty", lambda p: max(abs(p[0]), abs(p[1])), (2 / 3, 2 / 3), 2 / 3))
for _, norm, q, r in NORMS:
    assert abs(q[0] + 2 * q[1] - 2) < 1e-12 and abs(norm(q) - r) < 1e-12
    assert all(norm((2 - 2 * s / 1000, s / 1000)) >= r - 1e-12 for s in range(-1000, 2001))

ALT = ("Three panels with the line x_1 + 2 x_2 = 2. The ball of the 1-norm is a square on its corner and touches the "
       "line at its corner (0, 1). The disc touches it at (0.4, 0.8). The ball of the max norm is a square with level "
       "sides and touches it at its corner (2/3, 2/3).")


@figure("c6-sprs-balls", size=(FULL * 0.95, 1.75), panels=3, share=True, aspect="equal", alt=ALT)
def balls(*panels):
    for a, (name, _, q, r) in zip(panels, NORMS):
        a.axes(-1.2, 1.7, -1.15, 1.5, xlabel="x_1", ylabel="x_2", xticks=(), yticks=(), over=0.1)
        if name == "1":
            a.region([(r, 0), (0, r), (-r, 0), (0, -r)], edge="ink")
        elif name == "2":
            a.region([(r * math.cos(t * math.pi / 60), r * math.sin(t * math.pi / 60)) for t in range(120)], edge="ink")
        else:
            a.region([(r, r), (-r, r), (-r, -r), (r, -r)], edge="ink")
        a.segment((-0.9, 1.45), (1.7, 0.15), color="accent", width=1.0)
        a.point(q, color="accent", r=2.2)
        a.label((1.15, -1.1), rf"\lVert x\rVert_{{{name}}}={fmt(r)}", size="scriptsize", pos="center")


def fmt(r):
    return {1.0: "1"}.get(r, "2/3" if abs(r - 2 / 3) < 1e-9 else r"2/\sqrt5")
