"""S18, Chapter 1, fig:dbl-mirror (05-dbl-back-in-time.md).

Points (t, 2^t) and (t, (1/2)^t) for t = -3..3. They are mirror images in the vertical axis.
"""
from mhb.figlib import figure

up = [(t, 2.0 ** t) for t in range(-3, 4)]
down = [(t, 0.5 ** t) for t in range(-3, 4)]
assert all((-t, y) in up for t, y in down)


@figure("s18-dbl-mirror", size=(3.4, 3.4), alt="Two sets of seven points for t from minus 3 to 3. The points of 2 to the power t rise from one eighth to 8. The points of one half to the power t fall from 8 to one eighth. Each set is the mirror image of the other in the vertical axis, and both pass through the point 0, 1.")
def mirror(c):
    c.axes(-3.6, 3.6, 0, 8.6, xlabel="t", ylabel="", xticks=[-3, -2, -1, 1, 2, 3], yticks=[1, 2, 4, 8])
    c.points(up, color="series1")
    c.points(down, color="series2", hollow=True)
    c.label(up[-1], "2^t", pos="left", color="series1")
    c.label(down[0], r"\left(\tfrac12\right)^t", pos="right", color="series2")
