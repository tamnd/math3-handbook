"""T4, Chapter 10, fig:cmul-reduction.

The reduction of [21, 34, 14], of discriminant -20, as a path of its root (solid). The root -0.810 + 0.106i goes
by tau -> tau + 1 to 0.190 + 0.106i (the root of [21, -8, 1]), by tau -> -1/tau to -4 + 2.236i (the root of
[1, 8, 21]), and by tau -> tau + 4 to sqrt(-5) in F (shaded). The dashed path takes the root -0.667 + 0.745i of
[3, 4, 3] through 0.333 + 0.745i to (-1 + sqrt(-5))/2, the root of [2, 2, 3].

The method: the program applies the three maps to the roots, checks each point against the root
(-b + sqrt(D))/(2a) of the form named in the caption, and checks the two end points lie in F.
"""

import math

from mhb.figlib import FULL, figure

S5 = math.sqrt(5)


def root(a, b, c):
    assert b * b - 4 * a * c == -20
    return complex(-b / (2 * a), S5 / a)


def near(z, w, tol=1e-12):
    return abs(z - w) < tol


SOLID = [root(21, 34, 14)]
SOLID.append(SOLID[-1] + 1)
SOLID.append(-1 / SOLID[-1])
SOLID.append(SOLID[-1] + 4)
for z, f in zip(SOLID, ((21, 34, 14), (21, -8, 1), (1, 8, 21), (1, 0, 5))):
    assert near(z, root(*f))
for z, (x, y) in zip(SOLID, ((-0.810, 0.106), (0.190, 0.106), (-4, 2.236), (0, 2.236))):
    assert abs(z.real - x) < 5e-4 and abs(z.imag - y) < 5e-4

DASHED = [root(3, 4, 3)]
DASHED.append(DASHED[-1] + 1)
DASHED.append(-1 / DASHED[-1])
for z, f in zip(DASHED, ((3, 4, 3), (3, -2, 2), (2, 2, 3))):
    assert near(z, root(*f))
for z, (x, y) in zip(DASHED, ((-0.667, 0.745), (0.333, 0.745))):
    assert abs(z.real - x) < 5e-4 and abs(z.imag - y) < 5e-4
for z in (SOLID[-1], DASHED[-1]):
    assert -0.5 - 1e-12 <= z.real < 0.5 and abs(z) >= 1

ALT = ("A shaded strip above the unit arc between Re tau = -1/2 and 1/2. A solid path of arrows starts near "
       "-0.81 + 0.11i, steps right by 1, jumps far left to -4 + 2.24i, then steps right by 4 to 2.24i in the "
       "strip. A dashed path starts at -0.67 + 0.75i, steps right by 1, and moves into the strip at "
       "-0.5 + 1.12i.")


@figure("t4-cmul-reduction", size=(FULL, 2.6), alt=ALT)
def reduction(c):
    top = 2.7
    c.view(-4.7, 1.2, -0.25, 2.9)
    c.axes(-4.5, 1.0, 0, 2.6, xlabel=r"\operatorname{Re}\tau", ylabel=r"\operatorname{Im}\tau",
           xticks=(-4, -3, -2, -1, 0, 1), yticks=(1, 2), over=0.12, halo=("y1",))
    arc = [(math.cos(math.radians(t)), math.sin(math.radians(t))) for t in range(60, 121)]
    c.region([(0.5, top)] + arc + [(-0.5, top)], color="muted")
    c.arc((0, 0), 1, 0, 180, color="muted", width=0.4, dash="dashed")
    for path, dash, col in ((SOLID, "solid", "series1"), (DASHED, "dashed", "series2")):
        pts = [(z.real, z.imag) for z in path]
        for p, q in zip(pts, pts[1:]):
            c.arrow(p, q, color=col, dash=dash)
        for p in pts:
            c.point(p, color=col)
    c.label((SOLID[0].real, SOLID[0].imag), "[21, 34, 14]", pos="above left", size="small", halo=True)
    c.label((SOLID[2].real, SOLID[2].imag), "[1, 8, 21]", pos="above", size="small")
    c.label((SOLID[3].real, SOLID[3].imag), r"\sqrt{-5}", pos="above right", size="small")
    c.label((DASHED[0].real, DASHED[0].imag), "[3, 4, 3]", pos="below right", size="small")
