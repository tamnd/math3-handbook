"""N3, Chapter 3, fig:cmpl-nested-empty.

The closed sets F_n = [n, infinity) of the line, drawn as rays at different heights. Each lies inside the one before,
and no real number lies in all of them, since a point x misses F_n for n > x. Their diameters are infinite.

The method: the program checks that each x in a grid of [0, 6] misses F_n for some n <= 7.
"""

import math

from mhb.figlib import FULL, figure

for k in range(61):
    x = k / 10
    assert any(x < n for n in range(1, 8))
ALT = ("A number line from 0 to 7. Above it, five rays start at 1, 2, 3, 4 and 5 and run off to the right with "
       "arrows, each one higher than the one before and shorter on the left. A point x on the line is missed by the "
       "rays that start to the right of it.")


@figure("n3-cmpl-nested-empty", size=(FULL, 1.6), alt=ALT)
def rays(c):
    c.view(-0.3, 7.6, -0.5, 2.9)
    c.number_line(0, 7, step=1, over=0.3, arrows="->")
    for n in range(1, 6):
        y = 0.45 * n
        c.path([(n, y), (7.2, y)], color="accent", width=1.1, arrow="->")
        c.point((n, y), color="accent", r=1.5)
        c.label((n, y), f"F_{n}", pos="left", size="footnotesize")
    c.point((2.6, 0), "x", pos="above", color="ink", r=1.4)
