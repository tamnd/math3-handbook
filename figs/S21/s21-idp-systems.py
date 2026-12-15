"""S21, Chapter 9, fig:idp-systems (04-idp-systems.md).

Left: three parts in series between an input and an output. Right: three parts in parallel. A part is a box.
"""
from mhb.figlib import FULL, figure

W, H = 0.9, 0.6  # size of a part


def part(c, x, y, name):
    c.polygon([(x - W / 2, y - H / 2), (x + W / 2, y - H / 2), (x + W / 2, y + H / 2), (x - W / 2, y + H / 2)],
              color="ink", fill="light")
    c.label((x, y), name, pos="center", size="footnotesize")


@figure("s21-idp-systems", size=(FULL * 0.9, 1.6), alt="Two diagrams. Left: a line from an input point passes through three boxes, parts 1, 2 and 3, one after the other, to an output point. Right: a line from an input point splits into three branches, each with one box, parts 1, 2 and 3, and the branches join again at an output point.")
def systems(c):
    # series
    xs = [1.2, 2.6, 4.0]
    c.point((0, 0))
    c.point((5.2, 0))
    c.segment((0, 0), (xs[0] - W / 2, 0))
    for i in range(2):
        c.segment((xs[i] + W / 2, 0), (xs[i + 1] - W / 2, 0))
    c.segment((xs[2] + W / 2, 0), (5.2, 0))
    for i, x in enumerate(xs, start=1):
        part(c, x, 0, str(i))
    c.text((2.6, -1.75), "in series", pos="center", size="footnotesize")
    # parallel
    x0, x1, xm = 7.0, 10.6, 8.8
    c.point((x0, 0))
    c.point((x1, 0))
    for i, y in enumerate([0.9, 0, -0.9], start=1):
        c.path([(x0, 0), (x0 + 0.6, y), (xm - W / 2, y)])
        c.path([(xm + W / 2, y), (x1 - 0.6, y), (x1, 0)])
        part(c, xm, y, str(i))
    c.text((xm, -1.75), "in parallel", pos="center", size="footnotesize")
