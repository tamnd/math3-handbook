"""S15, Chapter 7, fig:cs-shifted (01-cs-square-equal.md).

The graph of y = (x - 2)^2 up to the height 10.5 and three horizontal lines: y = 9 meets it at x = -1 and x = 5,
y = 0 touches it at x = 2, and y = -1 misses it.
"""
from mhb.figlib import WIDE, figure

f = lambda x: (x - 2) ** 2
assert f(-1) == 9 and f(5) == 9 and f(2) == 0


def halo_axes(c, *args, **kw):
    """Draw the axes and put a halo under each tick label, because the curves cross them."""
    n0 = len(c.items)
    c.axes(*args, **kw)
    for it in c.items[n0:]:
        if it["kind"] == "label":
            it["halo"] = True


@figure("s15-cs-shifted", size=(WIDE, 2.4), aspect="auto", alt="A cup-shaped graph of y = (x - 2) squared with its lowest point at (2, 0). A horizontal line at height 9 meets it at x = -1 and x = 5. The line y = 0 touches it at x = 2. A dashed line at height -1 lies below the whole graph.")
def shifted(c):
    # The line y = 9 runs through the tick label 9, so that label sits above left of its tick.
    halo_axes(c, -2.5, 6.5, -2, 11, xticks=[-1, 2, 5], yticks=[3, 6, 9], grid=True, yticklabels=["3", "6", ""])
    c.label((0, 9), "9", pos="above left", size="footnotesize", gap=2.6)
    x0, x1 = 2 - 10.5 ** 0.5, 2 + 10.5 ** 0.5
    xs = [x0 + (x1 - x0) * k / 200 for k in range(201)]
    c.curve([(x, f(x)) for x in xs], color="ink")
    c.segment((-2.3, 9), (6.3, 9), color="accent")
    c.segment((-2.3, -1), (6.3, -1), color="muted", dash="dashed")
    c.point((-1, 9), pos="above left", color="accent")
    c.point((5, 9), pos="above right", color="accent")
    c.point((2, 0), pos="below", color="accent")
    c.label((-2.3, 9), "y = 9", pos="above right", size="footnotesize", color="accent")
    c.label((6.3, -1), "y = -1", pos="below left", size="footnotesize", color="muted")
    c.label((4.6, 5.2), "y = (x - 2)^2", pos="right", size="footnotesize")
