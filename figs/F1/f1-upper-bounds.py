"""F1, Chapter 6, fig:upper-bounds. The set S = [0, 1) on the real line, its upper bounds and its least upper bound.

The set S is a thick segment from 0 to 1, closed at 0 and open at 1. Its upper bounds form the ray [1, infinity),
drawn above the line in the accent; the least of them, 1, is a filled dot. The method: the program tests numbers of a
fine grid against the definition of upper bound, with the points 0 and 1 - 10^-k of S, and checks that the upper
bounds found are exactly the grid points at least 1.
"""

import numpy as np

from mhb.figlib import figure, style

grid = np.round(np.linspace(-0.5, 2.5, 301), 6)
SAMPLE = [0.0] + [1 - 10.0 ** -k for k in range(1, 12)]
UB = [u for u in grid if all(s <= u for s in SAMPLE)]
assert all((u in UB) == (u >= 1) for u in grid) and min(UB) == 1.0

ALT = ("A horizontal number line from -0.5 to 2.5 with ticks at 0, 1 and 2. A thick black segment from 0 to 1 is the "
       "set S, with a filled dot at 0 and a hollow dot at 1. Above the line, a coloured ray starts at 1 and goes to "
       "the right: the upper bounds. A filled coloured dot at 1 marks the least upper bound.")


@figure("f1-upper-bounds", size=(3.6, 1.0), alt=ALT)
def bounds(c):
    c.arrow((-0.5, 0), (2.6, 0), color="muted", width=style.AXIS)
    for t in (0, 1, 2):
        c.segment((t, -0.06), (t, 0.06), color="muted")
        c.label((t, -0.06), str(t), pos="below", size="footnotesize")
    c.segment((0, 0), (1, 0), color="ink", width=style.CURVE * 1.6)
    c.point((0, 0), color="ink", r=2.0)
    c.point((1, 0), color="ink", hollow=True, r=2.0)
    c.label((0.5, 0.05), "S", pos="above")
    c.arrow((1, 0.35), (2.55, 0.35), color="accent", width=style.CURVE)
    c.point((1, 0.35), color="accent", r=2.2)
    c.label((1.8, 0.38), "\\text{upper bounds}", pos="above", color="accent", size="footnotesize")
    c.helper((1, 0), (1, 0.35))
