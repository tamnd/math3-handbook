"""S15, Chapter 9, fig:par-three-points (05-par-three-points.md).

(a) The points (0, 3), (1, 0), (2, -1) and the parabola y = x^2 - 4x + 3 through them. (b) The line y = 3 - 3x through
the first two points (muted), the correction y = x(x - 1) (dashed), which is 0 at x = 0 and x = 1, and their sum, the
parabola (ink).
"""
from mhb.figlib import FULL, figure

f = lambda x: x * x - 4 * x + 3
line = lambda x: 3 - 3 * x
corr = lambda x: x * (x - 1)
assert all(f(x) == line(x) + corr(x) for x in range(-3, 6))
PTS = [(0, 3), (1, 0), (2, -1)]
assert all(f(x) == y for x, y in PTS)


def halo_axes(c, *args, **kw):
    """Draw the axes and put a halo under each tick label, because the curves cross them."""
    n0 = len(c.items)
    c.axes(*args, **kw)
    for it in c.items[n0:]:
        if it["kind"] == "label":
            it["halo"] = True


@figure("s15-par-three-points", size=(FULL, 2.5), panels=2, share=True, aspect="auto", alt="Two panels. In the first, three marked points and the upward parabola through them. In the second, a falling straight line through the first two points, a dashed small parabola through x = 0 and x = 1 on the x-axis, and the first parabola, which is their sum.")
def three(p, q):
    for panel in (p, q):
        halo_axes(panel, -1.2, 4.4, -2.2, 6.4, xticks=[2, 3, 4], yticks=[-1, 2, 4, 6], grid=True)
        panel.function(f, -0.6, 4.4, color="ink")
    for x, y in PTS:
        p.point((x, y), color="accent")
    p.label((0, 3), "(0, 3)", pos="left", size="footnotesize")
    p.label((1, 0), "(1, 0)", pos="below left", size="footnotesize")
    p.label((2, -1), "(2, -1)", pos="below", size="footnotesize")
    p.caption = "$y = x^2 - 4x + 3$"
    q.function(line, -0.9, 1.6, color="muted")
    q.function(corr, -1.1, 2.9, color="accent", dash="dashed")
    q.point((0, 3), color="accent")
    q.point((1, 0), color="accent")
    q.label((1.6, -1.6), "y = 3 - 3x", pos="right", size="footnotesize", color="muted")
    q.label((2.8, 5.0), "y = x(x - 1)", pos="left", size="footnotesize", color="accent")
    q.caption = "line plus correction"
