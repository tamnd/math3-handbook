"""N8, Chapter 10, fig:pont-dual-pairs. The four groups and their duals.

The boxes hold R, T, Z and Z/NZ. Compact groups are in the accent, discrete groups have a double frame. An arrow leads
from each group to its dual. The program checks that the dual of a compact group is discrete and the other way round.
"""

import math

from mhb.figlib import FULL, figure

# name: (label, x, compact, discrete, dual)
GROUPS = {
    "R": (r"\mathbb{R}", 0.0, False, False, "R"),
    "T": (r"\mathbb{T}", 2.6, True, False, "Z"),
    "Z": (r"\mathbb{Z}", 5.2, False, True, "T"),
    "F": (r"\mathbb{Z}/N\mathbb{Z}", 7.8, True, True, "F"),
}
for _, _, compact, discrete, dual in GROUPS.values():
    assert (GROUPS[dual][3], GROUPS[dual][2]) == (compact, discrete)

ALT = ("Four boxes in a row. The box of the line and the box of the finite cyclic group have an arrow that returns to "
       "the same box. The box of the circle and the double box of the integers are joined by two arrows in opposite "
       "directions. The circle and the finite group are coloured; the integers and the finite group have double "
       "frames.")
W, H = 0.65, 0.42


@figure("n8-pont-dual-pairs", size=(FULL * 0.8, 1.3), aspect="equal", alt=ALT)
def pairs(c):
    for name, (tex, x, compact, discrete, dual) in GROUPS.items():
        color = "accent" if compact else "ink"
        c.rounded_rect(x - W, -H, x + W, H, 0.12, color=color, width=1.0)
        if discrete:
            e = 0.09
            c.rounded_rect(x - W - e, -H - e, x + W + e, H + e, 0.18, color=color, width=0.7)
        c.label((x, 0), tex, pos="center", color=color)
        if dual == name:
            top = H + (0.09 if discrete else 0) + 0.04
            pts = [(x + 0.3 * math.cos(t), top + 0.42 * math.sin(t)) for t in
                   [math.pi * k / 40 for k in range(41)]]
            c.path(pts, arrow="->", width=0.9)
    x0, x1 = GROUPS["T"][1] + W + 0.08, GROUPS["Z"][1] - W - 0.17
    c.arrow((x0, 0.16), (x1, 0.16), width=0.9)
    c.arrow((x1, -0.16), (x0, -0.16), width=0.9)
