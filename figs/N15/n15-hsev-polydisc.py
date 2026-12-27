"""N15, Chapter 1, fig:hsev-polydisc. A bidisc and the unit ball in the plane of the absolute values.

Each point of the picture stands for the points of the space with these absolute values. The program checks with random
points that the bidisc is the rectangle and that the ball is the quarter of a disc.
"""

import numpy as np

from mhb.figlib import WIDE, figure

R = (2.0, 1.4)
rng = np.random.default_rng(15)
z = rng.normal(size=(500, 2)) + 1j * rng.normal(size=(500, 2))
p = np.abs(z)
assert np.array_equal((p[:, 0] < R[0]) & (p[:, 1] < R[1]), np.max(p / np.array(R), axis=1) < 1)
assert np.allclose(np.sum(np.abs(z) ** 2, axis=1), p[:, 0] ** 2 + p[:, 1] ** 2)

ALT = ("Two pictures with the axes |z| and |w|, only for values at least 0. Left: a filled rectangle with the corner at "
       "the point (r1, r2). Its right side and its upper side are thick, and the corner is a dot with the label torus. "
       "Right: a filled quarter of a disc with radius 1 and a thick arc as its boundary.")


@figure("n15-hsev-polydisc", size=(WIDE, 2.0), panels=2, alt=ALT)
def polydisc(a, b):
    for c in (a, b):
        c.view(-0.35, 2.9, -0.45, 2.35)
        c.axes(0, 2.45, 0, 1.95, xlabel=r"\lvert z \rvert", ylabel=r"\lvert w \rvert", xticks=(), yticks=(), zero="",
               over=0.2)
    a.region([(0, 0), (R[0], 0), R, (0, R[1])], k=0.85)
    a.path([(R[0], 0), R, (0, R[1])], color="accent", width=1.8)
    a.point(R, r=2.6)
    a.text((R[0], R[1] + 0.12), "torus", pos="above", size="footnotesize")
    a.label((R[0], 0), "r_1", pos="below", size="footnotesize")
    a.label((0, R[1]), "r_2", pos="left", size="footnotesize")
    s = 1.6
    t = np.linspace(0, np.pi / 2, 80)
    arc = np.column_stack([s * np.cos(t), s * np.sin(t)])
    b.region([(0, 0), *map(tuple, arc)], k=0.85)
    b.path(arc, color="accent", width=1.8)
    b.label((s, 0), "1", pos="below", size="footnotesize")
    b.label((0, s), "1", pos="left", size="footnotesize")
    a.caption, b.caption = "bidisc", "unit ball"
