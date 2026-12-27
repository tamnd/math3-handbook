"""N23, Chapter 10, fig:lopc-bromwich. The line of Bromwich closed by arcs, and the loop around a cut."""

import math

from mhb.figlib import FULL, figure

C = 0.7
RADII = (1.9, 2.75)
POLES = ((-1, 0), (0, 2), (0, -2))
Y = 3.1

assert [sum(math.hypot(x - C, y) < r for x, y in POLES) for r in RADII] == [1, 3]
assert all(abs(math.hypot(x - C, y) - r) > 0.15 for x, y in POLES for r in RADII)

ALT = ("Left: a vertical line to the right of the imaginary axis with an arrow up. Two half circles around its point on the real "
       "axis lie to the left of it. The small one encloses the cross at minus 1, the large one also the crosses at 2i and minus 2i. "
       "Right: a thick segment from minus i to i on the imaginary axis, a closed loop around it against the clock, and the "
       "vertical line on the right of the loop.")


def cross(c, p, e=0.11):
    x, y = p
    c.segment((x - e, y - e), (x + e, y + e), color="series2", width=1.3)
    c.segment((x - e, y + e), (x + e, y - e), color="series2", width=1.3)


@figure("n23-lopc-bromwich", size=(FULL * 0.9, 2.9), alt=ALT, panels=2, share=False)
def bromwich(left, right):
    for c in (left, right):
        c.view(-2.6, 2.0, -Y, Y)
        c.segment((-2.6, 0), (2.0, 0), color="muted", width=0.5)
        c.segment((0, -Y), (0, Y), color="muted", width=0.5)
        c.label((-2.35, Y - 0.25), "s", pos="center", size="small")
    c = left
    c.segment((C, -Y), (C, Y), color="series1", width=1.4)
    c.path([(C, 0.6), (C, 1.1)], color="series1", width=1.4, arrow="->")
    c.label((C, 0), "c", pos="below right", size="footnotesize", gap=3)
    for k, r in enumerate(RADII):
        arc = [(C - r * math.sin(math.pi * j / 120), r * math.cos(math.pi * j / 120)) for j in range(121)]
        c.path(arc, color="series3", width=1.1)
        c.path(arc[24:31], color="series3", width=1.1, arrow="->")
        a = math.radians(222)
        c.label((C + r * math.cos(a), r * math.sin(a)), f"C_{k + 1}", pos="below left", size="footnotesize",
                color="series3", gap=2)
    for p in POLES:
        cross(c, p)
    c.label((-1, 0), "-1", pos="below right", size="footnotesize", color="series2", gap=5)
    c.label((0, 2), "2i", pos="above right", size="footnotesize", color="series2", gap=4)
    c.label((0, -2), "-2i", pos="below right", size="footnotesize", color="series2", gap=4)
    d = right
    x = 1.15
    d.segment((x, -Y), (x, Y), color="series1", width=1.4)
    d.path([(x, 0.6), (x, 1.1)], color="series1", width=1.4, arrow="->")
    d.label((x, 0), "c", pos="below right", size="footnotesize", gap=3)
    d.segment((0, -1), (0, 1), color="series2", width=2.4)
    d.point((0, 1), color="series2", r=2.0)
    d.point((0, -1), color="series2", r=2.0)
    q = 0.45
    loop = [(q * math.cos(math.pi * j / 60), 1 + q * math.sin(math.pi * j / 60)) for j in range(61)]
    loop += [(-u, -v) for u, v in loop]
    d.path(loop, color="series3", width=1.2, closed=True)
    d.path([(q, 0.3), (q, 0.75)], color="series3", width=1.2, arrow="->")
    d.path([(-q, 0.75), (-q, 0.3)], color="series3", width=1.2, arrow="->")
    d.label((0, 1), "i", pos="left", size="footnotesize", color="series2", gap=3)
    d.label((0, -1), "-i", pos="right", size="footnotesize", color="series2", gap=2)
    d.label((-q, 0.9), r"\gamma", pos="left", size="small", color="series3", gap=4)
