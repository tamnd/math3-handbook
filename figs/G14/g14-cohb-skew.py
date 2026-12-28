"""G14, Chapter 8, fig:cohb-skew. Two skew lines that come to meet, and the two points s = 0 and s = t over the base."""

from mhb.figlib import FULL, figure

T = (1.0, 0.5, 0.0)                   # the parameters of the three pictures
GAP = 4.4
LIFT = 1.6


def project(x, y, z):
    """A view from the side: x to the right, y into the picture, z up."""
    return (0.95 * x + 0.62 * y, -0.18 * x + 0.36 * y + LIFT * z)


def over(t):
    return sorted({0.0, t})           # the roots of s(s - t)


assert [len(over(t)) for t in T] == [2, 2, 1]

ALT = ("Three pictures from left to right for t = 1, t = 1/2 and t = 0. In the first two a line L in a plane and a line "
       "L_t above the plane do not meet, and the distance is smaller in the second picture. For t = 0 the lines cross, "
       "and an arrow goes up from the common point. Below, over the t-axis, two lines s = t and s = 0 come closer from "
       "left to right and cross over t = 0.")


@figure("g14-cohb-skew", size=(FULL, 3.6), alt=ALT)
def skew(c):
    for i, t in enumerate(T):
        dx = i * GAP

        def at(x, y, z, dx=dx):
            u, v = project(x, y, z)
            return (u + dx, v)

        c.region([at(-1.5, -1.3, 0), at(1.5, -1.3, 0), at(1.5, 1.3, 0), at(-1.5, 1.3, 0)], color="muted", k=0.93,
                 edge="muted", width=0.6)
        c.segment(at(0, -1.3, 0), at(0, 1.3, 0), color="series1", width=1.7)
        if t:
            c.segment(at(0, 0, 0), at(0, 0, t), color="muted", width=0.8, dash="dashed")
        c.segment(at(-1.5, 0, t), at(1.5, 0, t), color="series2", width=1.7)
        c.label(at(0, -1.3, 0), "L", pos="below", size="small", color="series1")
        c.label(at(1.5, 0, t), "L_t" if t else "L_0", pos="right" if t else "below right", size="small", color="series2")
        if not t:
            c.arrow(at(0, 0, 0), at(0, 0, 0.75), color="series3", width=1.6)
            c.point(at(0, 0, 0), color="series3", r=3.0)
    # The scheme s(s - t) = 0 over the t-axis, with t going down from 1 to 0 and on to negative values.
    y0, up, step = -2.9, 1.0, 2 * GAP
    x = {t: step * (1 - t) for t in (1.12, *T, -0.12)}
    c.segment((x[1.12], y0), (x[-0.12], y0), color="series1", width=1.4)
    c.segment((x[1.12], y0 + 1.12 * up), (x[-0.12], y0 - 0.12 * up), color="series2", width=1.4)
    c.segment((x[1.12], y0 - 1.0), (x[-0.12], y0 - 1.0), color="ink", width=0.9)
    for t, name in zip(T, ("1", r"\frac{1}{2}", "0")):
        c.segment((x[t], y0 - 1.0), (x[t], y0 + t * up), color="light", width=0.7)
        for s in over(t):
            c.point((x[t], y0 + s * up), color="ink" if t else "series3", r=2.6)
        c.point((x[t], y0 - 1.0), color="ink", r=2.0)
        c.label((x[t], y0 - 1.1), f"t = {name}", pos="below", size="footnotesize")
    c.label((x[1.12] - 0.1, y0), "s = 0", pos="left", size="footnotesize", color="series1")
    c.label((x[1.12] - 0.1, y0 + 1.12 * up), "s = t", pos="left", size="footnotesize", color="series2")
