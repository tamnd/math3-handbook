"""N4, Chapter 2, fig:lsys-jordan-shear. The flow of a Jordan block.

(a) N = [[0, 1], [0, 0]] has e^{tN} = [[1, t], [0, 1]], a shear. The unit square and its images at t = 1 and t = 2
are drawn, with horizontal orbits: to the right above the axis x2 = 0, to the left below, and points on the axis
fixed. (b) The degenerate node x' = (-I + N) x: the orbits that enter [-2, 2]^2 through its edge, with the one
eigenline, the first axis, in the accent colour. The program checks e^{tN} against the series and that the
orbits of (b) end along the first axis.
"""

import numpy as np
from n4kit import eigenlines, expm, frame, linear_orbit, portrait

from mhb.figlib import FULL, figure, style

N = np.array([[0.0, 1.0], [0.0, 0.0]])
J = -np.eye(2) + N
BOX = (-2.0, 2.0, -2.0, 2.0)
for t in (1.0, 2.0):
    assert np.allclose(expm(N, t), [[1, t], [0, 1]])
SQ = np.array([[0.0, 0.0], [1.0, 0.0], [1.0, 1.0], [0.0, 1.0]])
END = linear_orbit(J, (-2.0, 1.5), 0.0, 20.0)[-1]
assert abs(END[1] / END[0]) < 0.06

ALT = ("Left: the unit square and two parallelograms, its images after times 1 and 2, leaning further right each "
       "time; horizontal lines with arrows to the right above the axis and to the left below it. Right: orbits "
       "that all run into the origin and turn to come in along the horizontal axis, drawn in the accent colour.")
H_IN = 2.0


@figure("n4-lsys-jordan-shear", size=(FULL, H_IN), panels=2, alt=ALT)
def jordan_shear(a, b):
    a.view(-1.2, 3.8, -1.2, 1.6)
    a.caption = "the shear $e^{tN}$"
    for y in (-0.8, 0.5, 1.4):
        a.segment((-1.2, y), (3.8, y), color="light", width=style.GRID)
        d = 0.35 * np.sign(y)
        a.arrow((-0.9 if y > 0 else -0.5, y), ((-0.9 if y > 0 else -0.5) + d, y), color="muted",
                width=style.CTRL)
    a.segment((-1.2, 0), (3.8, 0), color="muted", width=style.CTRL)
    for t, col, ds in ((0.0, "ink", "solid"), (1.0, "muted", "dashed"), (2.0, "muted", "solid")):
        P = SQ @ expm(N, t).T
        a.path([tuple(p) for p in P], color=col, width=style.VECTOR, dash=ds, closed=True)
        a.label(tuple(P[2]), f"t = {t:g}", pos="above", color=col)
    frame(b, *BOX)
    b.caption = "$-I + N$"
    portrait(b, J, BOX, t1=14.0, n=700, at=0.3)
    eigenlines(b, J, BOX)
    b.point((0, 0), color="ink", r=2.0)
