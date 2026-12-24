"""T8, Chapter 1, fig:dgeo-box. The lattice of the points (q, q sqrt 2 - p) and the box |x| <= 6, |y| <= 1/6.

The program checks the area 4 of the box and the covolume 1 of the lattice, and that the box contains exactly the
lattice points 0 and +-(5, 5 sqrt 2 - 7).
"""

import math

from mhb.figlib import FULL, figure

R = math.sqrt(2)
Q = 6
PTS = [(q, q * R - p) for q in range(-8, 9) for p in range(-14, 15) if abs(q * R - p) <= 0.72]
IN = [(x, y) for x, y in PTS if abs(x) <= Q and abs(y) <= 1 / Q]
assert abs(2 * Q * 2 / Q - 4) < 1e-12
assert abs(1 * (-1) - R * 0) == 1
assert sorted(x for x, _ in IN) == [-5, 0, 5] and abs(IN[-1][1] - 0.0710) < 1e-3

ALT = ("Lattice points in the plane, one or two on each vertical line at a whole number. A flat shaded box from -6 to 6 "
       "has the height one third. It contains the point 0 and the two opposite points at 5 and -5, and no other point.")


@figure("t8-dgeo-box", size=(FULL, 2.6), alt=ALT, aspect="auto")
def plot(c):
    c.region([(-Q, -1 / Q), (Q, -1 / Q), (Q, 1 / Q), (-Q, 1 / Q)], color="accent", edge="accent", width=0.8)
    c.axes(-8, 8, -0.75, 0.75, xlabel="x", ylabel="y", xticks=[-6, -5, 5, 6], yticks=[-0.5, 0.5],
           yticklabels=[r"-\frac12", r"\frac12"], over=0.12, bare=["x-6", "x-5", "x5", "x6"], zero="")
    for p in (p for p in PTS if p not in IN):
        c.point(p, color="ink", r=1.5)
    for p in IN:
        c.point(p, color="accent", r=2.6)
    c.label((5, 5 * R - 7), "(5, 0.071)", pos="above", size="footnotesize", gap=9)
    c.label((-5, 7 - 5 * R), "(-5, -0.071)", pos="below", size="footnotesize", gap=9)
