"""F14, Chapter 11, fig:tnag-jordan. The map T = [[2, 1], [0, 2]] on the unit square: first T_u, then T_s.

The program checks T = T_s T_u = T_u T_s, that T_u - 1 has the square 0, and the areas 1 and 4.
"""

import numpy as np

from mhb.figlib import FULL, figure, style, tint

T, Ts, Tu = np.array([[2, 1], [0, 2]]), 2 * np.eye(2), np.array([[1, 0.5], [0, 1]])
assert (Ts @ Tu == T).all() and (Tu @ Ts == T).all() and not ((Tu - np.eye(2)) @ (Tu - np.eye(2))).any()
assert np.linalg.det(Tu) == 1 and round(np.linalg.det(T)) == 4

ALT = ("Three pictures in a row, each on a pair of axes, with arrows between them. First the unit square with the vectors "
       "e_1 and e_2. The arrow T_u goes to a parallelogram with the sides (1, 0) and (1/2, 1), which has the same base and the "
       "same height. The arrow T_s goes to the parallelogram with the sides (2, 0) and (1, 2), which is twice as large in each "
       "direction.")


@figure("f14-tnag-jordan", size=(FULL, 1.75), alt=ALT)
def jordan(a):
    steps = ((0.0, np.eye(2), ("e_1", "e_2"), 1.5), (4.0, Tu, ("T_u e_1", "T_u e_2"), 2.0), (8.6, T, ("T e_1", "T e_2"), 3.4))
    for x, M, names, r in steps:
        o = np.array([x, 0.0])
        a.path([o - (0.35, 0), o + (r, 0)], color="muted", width=style.AXIS, arrow="->")
        a.path([o - (0, 0.35), o + (0, 2.35)], color="muted", width=style.AXIS, arrow="->")
        u, v = M[:, 0], M[:, 1]
        a.polygon([o, o + u, o + u + v, o + v], fill=tint("accent", 0.85), color="muted", width=style.CONSTR)
        a.path([o, o + u], color="ink", width=style.CURVE, arrow="->")
        a.path([o, o + v], color="accent", width=style.CURVE, arrow="->")
        a.label(o + u / 2, names[0], pos="below", size="footnotesize")
        a.label(o + v, names[1], pos="above" if x else "above right", size="footnotesize", color="accent")
    for x0, x1, name in ((2.2, 3.2, "T_u"), (6.7, 7.7, "T_s")):
        a.path([(x0, 1.0), (x1, 1.0)], color="ink", width=style.VECTOR, arrow="->")
        a.label(((x0 + x1) / 2, 1.0), name, pos="above", size="small")
