"""N9, Chapter 10, fig:pcs-fan. Two integral solutions of Burgers' equation with the data 0 for x < 0 and 1 for x > 0.

The program asserts that the fan u = x/t and the jump at x = t/2 have the same flux balance: over [-1, 3] the integral
of u falls from 3 at t = 0 to 3 - t/2, because 1/2 leaves through the right end in each unit of time.
"""

from mhb.figlib import FULL, figure

T = 2.0


def fan(x, t):
    return 0.0 if x <= 0 else 1.0 if x >= t else x / t


def jump(x, t):
    return 0.0 if x < t / 2 else 1.0


N = 40000
for u in (fan, jump):
    for t in (0.7, T):
        total = sum(u(-1 + 4 * (k + 0.5) / N, t) for k in range(N)) * 4 / N
        assert abs(total - (3 - t / 2)) < 1e-3

ALT = ("Four panels. Top left, the plane with x across and t upward: vertical thin lines at the left, parallel sloped lines "
       "at the right, and between them a shaded wedge with lines from the origin. Top right: the vertical lines and the "
       "sloped lines both begin at a thick sloped line from the origin. Bottom left, the graph of u at the time 2: 0 up to "
       "x = 0, a straight rise to 1 at x = 2, then 1. Bottom right: 0 up to x = 1, then a jump to 1.")


@figure("n9-pcs-fan", size=(FULL * 0.95, 3.3), panels=4, cols=2, share=False, aspect="auto", alt=ALT)
def draw(a, b, c, d):
    top = 2.4
    for p in (a, b):
        p.axes(-1.5, 4, 0, top, xlabel="x", ylabel="t", xticks=[1, 2], yticks=[2], over=0.15, halo=("y2",))
    a.polygon([(0, 0), (0, top), (top, top)], fill="series1!14", color="series1", width=0.01)
    for k in range(6):
        x = -1.5 + 0.3 * k
        a.segment((x, 0), (x, top), color="muted", width=0.5)
    for k in range(1, 6):
        s = k / 6
        a.segment((0, 0), (s * top, top), color="muted", width=0.5)
    a.segment((0, 0), (top, top), color="series1", width=0.9)
    for k in range(1, 13):
        x = 0.3 * k
        end = min(top, 4 - x)
        a.segment((x, 0), (x + end, end), color="muted", width=0.5)
    a.label((0.95, 1.8), "\\frac xt", pos="center", halo=True)
    for k in range(9):
        x = -1.5 + 0.3 * k
        start = max(0.0, 2 * x)
        if start < top:
            b.segment((x, start), (x, top), color="muted", width=0.5)
    for k in range(-3, 13):
        x = 0.3 * k
        start = max(0.0, -2 * x)
        end = min(top, 4 - x)
        if start < end:
            b.segment((x + start, start), (x + end, end), color="muted", width=0.5)
    b.segment((0, 0), (top / 2, top), color="series1", width=1.6)
    for p in (c, d):
        p.axes(-1.5, 4, 0, 1.25, xlabel="x", ylabel="u", xticks=[1, 2], yticks=[1], over=0.12)
    c.path([(-1.5, 0), (0, 0), (T, 1), (4, 1)], color="series1", width=1.5)
    d.path([(-1.5, 0), (1, 0)], color="series1", width=1.5)
    d.path([(1, 1), (4, 1)], color="series1", width=1.5)
    d.segment((1, 0), (1, 1), color="series1", width=0.5, dash="dashed")
