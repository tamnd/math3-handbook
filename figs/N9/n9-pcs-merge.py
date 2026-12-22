"""N9, Chapter 10, fig:pcs-merge. Burgers' equation with the data 2, 1, 0: two shocks join at (3/2, 1).

The program asserts the speeds and the meeting point of the shocks x = 3t/2 and x = 1 + t/2, and the shock x = t + 1/2.
"""

from fractions import Fraction as Q

from mhb.figlib import FULL, figure

assert Q(2 + 1, 2) == Q(3, 2) and Q(1 + 0, 2) == Q(1, 2) and Q(2 + 0, 2) == 1
assert Q(3, 2) * 1 == 1 + Q(1, 2) == 1 + Q(1, 2) * 1
LO, HI, TOP = -1.6, 3.4, 2.2


def left_end(x0):
    """The time at which the characteristic x0 + 2t with x0 < 0 meets a shock."""
    t = -2 * x0                                      # x0 + 2t = 3t/2
    return t if t <= 1 else 0.5 - x0                 # x0 + 2t = t + 1/2


def right_end(x0):
    """The time at which the vertical line at x0 > 1 meets a shock."""
    t = 2 * (x0 - 1)
    return t if t <= 1 else x0 - 0.5


assert left_end(-0.5) == 1 and right_end(1.5) == 1

ALT = ("The plane with x across and t upward. Two thick lines start at x = 0 and x = 1, join at x = 3/2 and t = 1, and go "
       "on as one thick line. Thin characteristics run into the thick lines from both sides. The values are 2 on the "
       "left, 1 in the triangle between the lines, and 0 on the right.")


@figure("n9-pcs-merge", size=(FULL * 0.7, 2.3), aspect="auto", alt=ALT)
def draw(c):
    c.axes(LO, HI, 0, TOP, xlabel="x", ylabel="t", xticks=[1], yticks=[1], over=0.12, halo=("y1",))
    for k in range(-24, 0):
        x = 0.25 * k
        t0, t1 = max(0.0, (LO - x) / 2), min(TOP, left_end(x))
        if t0 < t1:
            c.segment((x + 2 * t0, t0), (x + 2 * t1, t1), color="muted", width=0.5)
    for k in range(1, 5):
        x = 0.2 * k
        t = min(2 * x, 2 * (1 - x))                  # x + t meets 3t/2 or 1 + t/2
        assert t <= 1
        c.segment((x, 0), (x + t, t), color="muted", width=0.5)
    for k in range(5, 14):
        x = 0.25 * k
        c.segment((x, 0), (x, min(TOP, right_end(x))), color="muted", width=0.5)
    c.segment((0, 0), (1.5, 1), color="series1", width=1.6)
    c.segment((1, 0), (1.5, 1), color="series1", width=1.6)
    c.segment((1.5, 1), (TOP + 0.5, TOP), color="series1", width=1.6)
    c.point((1.5, 1), r=1.8)
    c.label((-0.6, 1.25), "u = 2", pos="center", size="footnotesize", halo=True)
    c.label((0.86, 0.36), "1", pos="center", size="footnotesize", halo=True)
    c.label((2.5, 0.9), "u = 0", pos="center", size="footnotesize", halo=True)
