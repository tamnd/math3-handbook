"""S20, Chapter 4, fig:gsq-insert (04-gsq-middle.md).

Three numbers between 2 and 162 on a number line from 0 to 170. Above: the arithmetic means 42, 82, 122 with hops
"+40". Below: the geometric means 6, 18, 54 with hops "times 3".
"""
from mhb.figlib import FULL, figure

AR = [2 + 40 * k for k in range(5)]
GE = [2 * 3 ** k for k in range(5)]
assert AR == [2, 42, 82, 122, 162] and GE == [2, 6, 18, 54, 162]


def arc(c, x0, x1, h, text, color):
    pts = [(x0 + t / 30 * (x1 - x0), h * 4 * (t / 30) * (1 - t / 30)) for t in range(31)]
    c.path(pts, color=color, arrow="->", width=0.8)
    c.label(((x0 + x1) / 2, h), text, pos="above" if h > 0 else "below", size="scriptsize", color=color)


@figure("s20-gsq-insert", size=(FULL, 1.9), aspect="auto", alt="A number line from 0 to 170 with dots at 2 and 162. Above the line, arcs of equal length marked plus 40 go through 42, 82 and 122. Below the line, arcs marked times 3 go through 6, 18 and 54, and get longer to the right.")
def insert(c):
    c.number_line(0, 170, 10, labels=False)
    for x0, x1 in zip(AR, AR[1:]):
        arc(c, x0, x1, 0.55, "+40", "accent")
    for x0, x1 in zip(GE, GE[1:]):
        arc(c, x0, x1, -0.2 - 0.004 * (x1 - x0), "\\times 3", "ink")
    for x in (2, 162):
        c.point((x, 0), color="ink", r=2.4)
    for x in AR[1:-1]:
        c.point((x, 0), color="accent", r=2.2)
    for x in GE[1:-1]:
        c.point((x, 0), color="ink", hollow=True, r=2.6)
    c.label((2, 0), "2", pos="above left", size="footnotesize")
    c.label((162, 0), "162", pos="above right", size="footnotesize")
    for x in AR[1:-1]:
        c.label((x, 0), str(x), pos="below", size="scriptsize", color="accent")
