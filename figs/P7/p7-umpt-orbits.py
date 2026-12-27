"""P7, Chapter 4, fig:umpt-orbits. The orbits of the group of the F test for q = 1 and n - p = 1 in the plane of (Z_1, Z_3).
Here F = Z_1^2/Z_3^2. The program checks that F is constant on the lines, also after a change of scale and signs.
"""

import math

from mhb.figlib import figure

R = 2.0
STYLE = {0.25: ("ink", "dashed"), 1.0: ("ink", "dotted"), 4.0: ("accent", "solid")}


def end(f, sx, sy):
    """The point of the line Z_1^2 = f Z_3^2 on the edge of the square, in the quadrant (sx, sy)."""
    s = math.sqrt(f)
    return (sx * R * min(1, s), sy * R * min(1, 1 / s))


for f in STYLE:
    for sx in (-1, 1):
        for sy in (-1, 1):
            x, y = end(f, sx, sy)
            for c in (0.3, 1.7):
                assert abs((c * x) ** 2 / (c * y) ** 2 - f) < 1e-12

ALT = ("The plane of Z1 and Z3. Three pairs of lines through 0, symmetric in both axes: steep dashed lines for F = 0.25, dotted "
       "diagonals for F = 1, and flat solid lines for F = 4. The two sectors around the horizontal axis, outside the solid "
       "lines, are tinted. The point 0 is an open circle.")


@figure("p7-umpt-orbits", size=(2.7, 2.7), alt=ALT)
def orbits(c):
    for s in (-1, 1):
        c.region([(0, 0), end(4.0, s, 1), end(4.0, s, -1)])
    c.axes(-R, R, -R, R, xlabel="Z_1", ylabel="Z_3", xticks=(), yticks=(), over=0.25, zero="")
    for f, (col, dash) in STYLE.items():
        for s in (-1, 1):
            c.segment(end(f, -s, -1), end(f, s, 1), color=col, width=1.1, dash=dash)
    c.point((0, 0), hollow=True, r=2.2)
    c.label(end(0.25, 1, 1), "F = 0.25", pos="above", size="footnotesize")
    c.label(end(1.0, 1, 1), "F = 1", pos="above right", size="footnotesize")
    c.label(end(4.0, 1, 1), "F = 4", pos="right", color="accent", size="footnotesize")
