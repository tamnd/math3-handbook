"""G8, Chapter 10, fig:scc-hantzsche-wendt.

The unit cell of the lattice Z^3 and the axes of the three screw motions
a(x, y, z) = (x + 1/2, -y + 1/2, -z), b(x, y, z) = (-x, y + 1/2, -z + 1/2), c(x, y, z) = (-x + 1/2, -y, z + 1/2).
The axis of a is y = 1/4, z = 0, that of b is x = 0, z = 1/4, and that of c is x = 1/4, y = 0. Each arrow has the length 1/2.
"""

import numpy as np

from mhb.figlib import FULL, figure
from mhb.figlib.space import box_edges

MAPS = {"a": lambda x, y, z: (x + 0.5, -y + 0.5, -z), "b": lambda x, y, z: (-x, y + 0.5, -z + 0.5),
        "c": lambda x, y, z: (-x + 0.5, -y, z + 0.5)}
AXES = {"a": ((0, 0.25, 0), (1, 0, 0)), "b": ((0, 0, 0.25), (0, 1, 0)), "c": ((0.25, 0, 0), (0, 0, 1))}
for n, (p, d) in AXES.items():
    p, d = np.array(p, float), np.array(d, float)
    assert np.allclose(MAPS[n](*(p + 0.1 * d)), p + 0.6 * d)
ALT = ("A cube with three lines in three different directions, each parallel to an edge. The lines do not meet. An arrow of "
       "half the length of the edge lies on each line.")


@figure("g8-scc-hantzsche-wendt", size=(0.7 * FULL, 2.9), view=(-62, 20), alt=ALT)
def picture(a):
    for p, q in box_edges((0, 0, 0), (1, 1, 1)):
        back = abs(p[1] - 1) < 1e-9 and abs(q[1] - 1) < 1e-9 and min(p[0], q[0]) < 1e-9 and min(p[2], q[2]) < 1e-9 or \
            (min(p[0], q[0]) < 1e-9 and max(p[0], q[0]) < 1e-9 and min(p[2], q[2]) < 1e-9 and max(p[2], q[2]) < 1e-9)
        a.path([p, q], color="muted", width=0.5 if back else 0.9, dash="dashed" if back else "solid")
    style = {"a": ("series1", "right"), "b": ("series2", "above right"), "c": ("series3", "above")}
    for n, (p, d) in AXES.items():
        p, d = np.array(p, float), np.array(d, float)
        colour, pos = style[n]
        end = p + (1.3 if n == "c" else 1.12) * d
        a.path([p - 0.12 * d, end], color=colour, width=1.0)
        a.path([p + 0.25 * d, p + 0.75 * d], color=colour, width=2.0, arrow="->")
        a.label(end, n, pos=pos, color=colour, size="normalsize")
    for o, e, pos in (((0, 0, 0), (0.25, 0, 0), "below left"), ((1, 0, 0), (1, 0.25, 0), "below right"),
                      ((0, 0, 0), (0, 0, 0.25), "left")):
        a.path([o, e], color="ink", width=1.8)
        a.label((np.array(o) + np.array(e)) / 2, r"\frac14", pos=pos, size="footnotesize", gap=3)
    a.point((0, 0, 0), r=1.6)
    a.label((0.75, 0, 0), "x", pos="below")
    a.label((1, 0.7, 0), "y", pos="below right")
    a.label((0, 0, 1), "z", pos="above left")
