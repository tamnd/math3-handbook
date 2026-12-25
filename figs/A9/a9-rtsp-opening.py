"""A9, Chapter 6, fig:rtsp-opening. The six roots of sl_3 as the corners of a regular hexagon, with their root vectors.

The function eps_i - eps_j is drawn as the difference of three unit vectors at angles of 120 degrees. The program checks
that the six differences have equal lengths, and that the angles between neighbors are 60 degrees.
"""

import math

from mhb.figlib import FULL, figure, tint

EPS = [(math.cos(math.radians(a)), math.sin(math.radians(a))) for a in (30, 150, 270)]
ROOTS = {(i, j): (EPS[i][0] - EPS[j][0], EPS[i][1] - EPS[j][1]) for i in range(3) for j in range(3) if i != j}
ANGLE = {k: math.degrees(math.atan2(v[1], v[0])) % 360 for k, v in ROOTS.items()}
ORDER = sorted(ROOTS, key=lambda k: ANGLE[k] + 1e-6 if ANGLE[k] < 359.9 else 0)
assert all(abs(math.hypot(*v) - math.sqrt(3)) < 1e-12 for v in ROOTS.values())
assert [round(ANGLE[k]) % 360 for k in ORDER] == [0, 60, 120, 180, 240, 300]
assert ORDER[0] == (0, 1)

ALT = ("A regular hexagon with an arrow from its center to each corner. The corners are labeled E_12, E_13, E_23, E_21, "
       "E_31 and E_32 in counterclockwise order, starting on the right, each with its function eps_i - eps_j. The center "
       "is labeled 0.")


@figure("a9-rtsp-opening", size=(FULL, 2.6), alt=ALT)
def opening(c):
    c.polygon([ROOTS[k] for k in ORDER], fill=tint("accent", 0.9), color="muted", width=0.5)
    for (i, j) in ORDER:
        v = ROOTS[(i, j)]
        c.arrow((0, 0), v, color="accent", width=1.0)
        text = rf"E_{{{i + 1}{j + 1}}},\ \varepsilon_{i + 1} - \varepsilon_{j + 1}"
        c.label(v, text, pos="right" if v[0] > 0 else "left", size="footnotesize")
    c.point((0, 0), r=2.0)
    c.label((0, 0), "0", pos="below", size="footnotesize", gap=5)
