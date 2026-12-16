"""S24, Chapter 9, fig:sec-speed (01-sec-average-rate.md).

The distance d = 5t^2 fallen by a stone against the time t. The secant from t = 1 to t = 3 has the slope 20 and the
secant from t = 1 to t = 2 has the slope 15: average speeds in metres per second.
"""
from mhb.figlib import WIDE, figure


def d(t):
    return 5 * t * t


assert (d(3) - d(1)) / 2 == 20 and (d(2) - d(1)) / 1 == 15
assert [d(t) for t in range(5)] == [0, 5, 20, 45, 80]

ALT = ("Axes with the time t from 0 to 3.3 seconds and the distance d from 0 to 55 metres. The curve d = 5 t squared "
       "rises more and more steeply. A line joins the points at t = 1 and t = 3, with slope 20, and a less steep "
       "line joins the points at t = 1 and t = 2, with slope 15.")


@figure("s24-sec-speed", size=(WIDE, 2.3), aspect="auto", alt=ALT)
def speed(c):
    c.axes(0, 3.4, 0, 55, xlabel="t", ylabel="d", xticks=[1, 2, 3], yticks=[10, 20, 30, 40, 50])
    c.function(d, 0, 3.3)
    c.segment((0.75, 5 + 20 * (0.75 - 1)), (3.2, 5 + 20 * 2.2), color="ink", width=0.9)
    c.segment((0.6, 5 + 15 * (0.6 - 1)), (2.6, 5 + 15 * 1.6), color="muted", width=0.9)
    for t in (1, 2, 3):
        c.point((t, d(t)), color="ink")
    c.text((2.0, 25), "slope 20", pos="above left", size="footnotesize")
    c.text((2.6, 29), "slope 15", pos="right", size="footnotesize", color="muted")
    c.label((3.3, d(3.3)), "d = 5t^2", pos="left", color="accent")
