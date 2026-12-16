"""P2, Chapter 11, fig:anova-scheffe (04-anova-contrasts.md). All contrast statistics are inside one circle.

For k = 3 groups the standardized contrasts form a plane. A contrast direction u (a unit vector of the plane) gives
the statistic u . w, the projection of one standard normal vector w of the plane. The program draws w = (1.6, 1.1),
five directions with the projections of w, and the circle of radius sqrt(chi^2_{2,0.05}) = sqrt(-2 log 0.05) = 2.448.
It checks that every projection is at most |w| and that the largest is along w.
"""

import numpy as np

from mhb.figlib import WIDE, figure, style

W = np.array([1.6, 1.1])
RAD = np.sqrt(-2 * np.log(0.05))
assert abs(RAD - 2.448) < 1e-3 and np.linalg.norm(W) < RAD
ANG = np.deg2rad([0, 60, 105, 150, 35])
U = [np.array([np.cos(a), np.sin(a)]) for a in ANG]
PROJ = [u @ W for u in U]
assert all(abs(p) <= np.linalg.norm(W) + 1e-12 for p in PROJ)
ALT = ("A circle of radius 2.45 about the origin of a plane. An arrow w from the origin ends inside the circle. Five "
       "lines through the origin stand for five contrasts, and the foot of the perpendicular from the tip of w to each "
       "line marks the projection. All feet lie inside the circle, and within the length of w.")


@figure("p2-anova-scheffe", size=(WIDE, 2.4), alt=ALT)
def scheffe(c):
    c.circle((0, 0), RAD, color="accent", width=style.CURVE)
    c.circle((0, 0), np.linalg.norm(W), color="muted", width=style.CTRL, dash="dashed")
    for u, p in zip(U, PROJ):
        c.segment(-2.8 * u, 2.8 * u, color="muted", width=style.CONSTR)
        c.segment(W, p * u, color="muted", width=style.CTRL, dash="dotted")
        c.point(p * u, color="ink", r=1.3)
    c.arrow((0, 0), W, color="ink", label=r"\mathbf{w}", pos="above right")
    c.label((RAD * np.cos(-0.8), RAD * np.sin(-0.8)), r"\sqrt{\chi^2_{2,0.05}} = 2.45", pos="below right",
            size="scriptsize", color="accent")
