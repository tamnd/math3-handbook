"""S24, Chapter 3, fig:ieq-estimate (01-ieq-rules.md).

The box 2 < x < 3, 1 < y < 2 in the plane, with the lines x - y = 0, 1 and 2. The box lies between the lines
x - y = 0 and x - y = 2, and touches them only at its corners (2, 2) and (3, 1): so 0 < x - y < 2.
"""
from mhb.figlib import HALF, figure

corners = [(2, 1), (3, 1), (3, 2), (2, 2)]
d = [x - y for x, y in corners]
assert min(d) == 0 and max(d) == 2
assert min(x * y for x, y in corners) == 2 and max(x * y for x, y in corners) == 6

ALT = ("Axes with x from 0 to 4 and y from 0 to 3. A shaded square box with corners (2, 1), (3, 1), (3, 2) and "
       "(2, 2). Three parallel dashed lines x - y = 0, x - y = 1 and x - y = 2 run up to the right. The line "
       "x - y = 0 passes through the corner (2, 2), the line x - y = 2 passes through the corner (3, 1), and the "
       "line x - y = 1 cuts the box through its middle.")


@figure("s24-ieq-estimate", size=(HALF + 0.6, 2.4), aspect="equal", alt=ALT)
def estimate(c):
    c.axes(0, 4.4, 0, 3.2, xticks=[1, 2, 3, 4], yticks=[1, 2, 3])
    c.region(corners, color="accent", k=0.75, edge="accent")
    for k in (0, 1, 2):
        lo = max(0, k)
        c.segment((lo, lo - k), (min(4.2, 3 + k), min(4.2, 3 + k) - k), color="ink", dash="dashed")
    c.label((3.0, 3.0), r"x - y = 0", pos="left", size="footnotesize")
    c.label((4.0, 3.0), r"x - y = 1", pos="right", size="footnotesize")
    c.label((4.2, 2.2), r"x - y = 2", pos="right", size="footnotesize")
    c.point((2, 2), color="accent")
    c.point((3, 1), color="accent")
