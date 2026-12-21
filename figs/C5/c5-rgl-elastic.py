"""C5, Chapter 4, fig:rgl-elastic. The unit balls of three penalties in the plane, each scaled to pass through
(1, 0): the l1 ball |b_1| + |b_2| <= 1, the ball of the elastic net penalty alpha ||b||_1 + (1 - alpha) ||b||^2 / 2
with alpha = 1/2, and the l2 ball. The elastic net ball has corners on the axes, like the l1 ball, and curved
sides, like the l2 ball."""

import numpy as np

from mhb.figlib import FULL, figure

ALPHA = 0.5
T = np.linspace(0, 2 * np.pi, 721)
U = np.c_[np.cos(T), np.sin(T)]
P1 = np.abs(U).sum(1)
LEVEL = ALPHA + (1 - ALPHA) / 2
# along the direction u the boundary is r u with alpha r ||u||_1 + (1 - alpha) r^2 / 2 = LEVEL
RE = (-ALPHA * P1 + np.sqrt((ALPHA * P1) ** 2 + 2 * (1 - ALPHA) * LEVEL)) / (1 - ALPHA)
EN = U * RE[:, None]
L1 = U / P1[:, None]
assert np.all(np.linalg.norm(L1, axis=1) <= RE + 1e-12) and np.all(RE <= 1 + 1e-12)
assert abs(RE[0] - 1) < 1e-12 and round(EN[90][0], 3) == round(EN[90][1], 3) == 0.581  # at 45 degrees

ALT = ("Three closed curves around the origin, all through the points (1, 0), (0, 1), (-1, 0) and (0, -1). The "
       "innermost is the square turned by 45 degrees, the l1 ball. The outermost is the unit circle. The elastic "
       "net ball lies between them: it has corners at the four points on the axes and curved sides that bulge "
       "outward.")


@figure("c5-rgl-elastic", size=(FULL, 2.4), aspect="equal", alt=ALT)
def elastic(c):
    c.axes(-1.3, 1.3, -1.3, 1.3, xlabel="b_1", ylabel="b_2", xticks=[-1, 1], yticks=[-1, 1], over=0.2,
           bare=("x1", "x-1", "y1", "y-1"))
    for p, lab, pos in (((1, 0), "1", "below right"), ((-1, 0), "-1", "below left"), ((0, 1), "1", "above left"),
                        ((0, -1), "-1", "below left")):
        c.label(p, lab, pos=pos, size="footnotesize", gap=4)
    c.path([tuple(p) for p in L1[::90]] + [tuple(L1[0])], color="series1", width=1.0)
    c.path([tuple(p) for p in EN], color="series2", width=1.0, dash="dashed")
    c.path([tuple(p) for p in U], color="series3", width=1.0, dash="dotted")
    c.text((0.45, 0.45), r"$\ell_1$", pos="below left", size="footnotesize", color="series1")
    c.text((0.75, 0.75), "elastic net", pos="above right", size="footnotesize", color="series2")
    c.text((-0.78, 0.78), r"$\ell_2$", pos="above left", size="footnotesize", color="series3")
