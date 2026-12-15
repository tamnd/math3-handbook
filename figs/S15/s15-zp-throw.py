"""S15, Chapter 6, fig:zp-throw (04-zp-problems.md).

A ball thrown straight up at 20 m/s has the height h = 20t - 5t^2 metres after t seconds (with g about 10 m/s^2).
It is 15 m high at t = 1 (on the way up) and at t = 3 (on the way down), and lands at t = 4. The program checks
these times and the top point (2, 20).
"""

from mhb.figlib import WIDE, figure


def h(t):
    return 20 * t - 5 * t * t


assert h(1) == h(3) == 15 and h(0) == h(4) == 0 and h(2) == 20
assert all(h(t / 10) <= 20 for t in range(0, 41))


@figure("s15-zp-throw", size=(WIDE, 2.3), aspect="auto", alt="The height of a ball against time, an arch from (0, 0) up to (2, 20) and down to (4, 0). A horizontal line at height 15 meets the arch at t = 1 and t = 3.")
def throw(c):
    c.axes(0, 4.6, 0, 22, xlabel="t", ylabel="h", xticks=[1, 2, 3, 4], yticks=[5, 10, 15, 20], grid=True)
    c.function(h, 0, 4, color="ink")
    c.segment((0, 15), (4.4, 15), color="accent")
    for t in (1, 3):
        c.helper((t, 0), (t, 15))
        c.point((t, 15), color="accent")
    c.point((4, 0), color="ink")
    c.label((4.4, 15), "h = 15", pos="above left", size="footnotesize", color="accent")
    c.label((2.0, 20), "h = 20t - 5t^2", pos="above", size="footnotesize")
