"""A4, Chapter 4, fig:ufd-sqrt-minus-five. The lattice Z[sqrt(-5)] and the circles of norm 1 to 9.

The point a + b sqrt(-5) is drawn at (a, b sqrt 5), so its distance from 0 is the square root of its norm a^2 + 5 b^2.
The circles of radius sqrt(n) for n = 1, ..., 9 are solid when some lattice point has norm n and dashed when none
has. The program finds the norms that occur, and checks that they are 1, 4, 5, 6 and 9, so 2, 3, 7 and 8 do not.
"""

import math

from mhb.figlib import FULL, figure, style

S5 = math.sqrt(5)
PTS = [(a, b) for a in range(-4, 5) for b in range(-1, 2)]
NORMS = {a * a + 5 * b * b for a in range(-4, 5) for b in range(-2, 3)}
HIT = [n for n in range(1, 10) if n in NORMS]
assert HIT == [1, 4, 5, 6, 9]

ALT = ("A rectangular lattice of dots at the points (a, b times root 5) for a from -4 to 4 and b from -1 to 1. Nine "
       "circles around the origin have the radii root 1 to root 9. The circles for the norms 1, 4, 5, 6 and 9 are "
       "solid and pass through lattice points; those for 2, 3, 7 and 8 are dashed and pass through none. The labels "
       "2, 1 + root minus 5 and 3 mark three points.")


@figure("a4-ufd-sqrt-minus-five", size=(FULL, 2.9), alt=ALT)
def sqrt5(c):
    c.path([(-4.4, 0), (4.6, 0)], color="muted", width=style.AXIS, arrow="->")
    c.path([(0, -3.0), (0, 3.2)], color="muted", width=style.AXIS, arrow="->")
    for n in range(1, 10):
        solid = n in NORMS
        c.circle((0, 0), math.sqrt(n), color="accent" if solid else "muted", width=style.CTRL,
                 dash="solid" if solid else "dashed")
    for a, b in PTS:
        c.point((a, b * S5), r=1.6)
    c.label((2, 0), "2", pos="below right", size="footnotesize", halo=True)
    c.label((3, 0), "3", pos="below right", size="footnotesize", halo=True)
    c.label((1, S5), r"1 + \sqrt{-5}", pos="above right", size="footnotesize", halo=True)
    c.label((math.sqrt(2) * 0.71, -math.sqrt(2) * 0.71), r"N = 2", pos="below left", size="scriptsize",
            color="muted", halo=True)
    c.label((math.sqrt(3) * 0.71, -math.sqrt(3) * 0.71 - 0.25), r"N = 3", pos="below left", size="scriptsize",
            color="muted", halo=True)
