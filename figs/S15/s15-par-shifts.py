"""S15, Chapter 9, fig:par-shifts (02-par-shifts.md).

(a) y = x^2 (muted) and y = x^2 + 3 (ink): the points (-1, 1), (0, 0), (2, 4) move up by 3. (b) y = x^2 (muted) and
y = (x - 3)^2 (ink): the same points move to the right by 3.
"""
from math import sqrt

from mhb.figlib import FULL, figure

PTS = [(-1, 1), (0, 0), (2, 4)]


def halo_axes(c, *args, **kw):
    """Draw the axes and put a halo under each tick label, because the curves cross them."""
    n0 = len(c.items)
    c.axes(*args, **kw)
    for it in c.items[n0:]:
        if it["kind"] == "label":
            it["halo"] = True


@figure("s15-par-shifts", size=(FULL, 2.4), panels=2, share=True, aspect="auto", alt="Two panels. In the first, a U-shaped curve and a copy of it 3 units higher, with three upward arrows from points of the first to points of the copy. In the second, the same curve and a copy 3 units to the right, with three arrows to the right.")
def shifts(p, q):
    for panel in (p, q):
        # The axes go to x = 6.7 and y = 8.8, so that the labels x and y sit clear of the tick labels 6 and 8.
        halo_axes(panel, -2.8, 6.7, -0.6, 8.8, xticks=[-2, 2, 4, 6], yticks=[2, 4, 6, 8], grid=True)
        panel.function(lambda x: x * x, -2.6, 2.6, color="muted")
    m = sqrt(5)
    p.function(lambda x: x * x + 3, -m, m, color="ink")
    for x, y in PTS:
        p.path([(x, y), (x, y + 3)], arrow="->", color="accent")
        p.point((x, y), color="muted")
        p.point((x, y + 3), color="accent")
    p.label((m, 8), "y = x^2 + 3", pos="right", size="footnotesize")
    p.caption = "up by 3"
    q.function(lambda x: (x - 3) ** 2, 0.4, 5.6, color="ink")
    for x, y in PTS:
        q.path([(x, y), (x + 3, y)], arrow="->", color="accent")
        q.point((x, y), color="muted")
        q.point((x + 3, y), color="accent")
    q.label((5.6, 6.76), "y = (x - 3)^2", pos="above left", size="footnotesize")
    q.caption = "to the right by 3"
