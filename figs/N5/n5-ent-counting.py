"""N5, Chapter 11, fig:ent-counting.

The counting function n(r) of the zeros k pi of sin z, a step function with jumps of 2 at pi, 2 pi, 3 pi, and so on,
and the line 2r/pi, for 0 <= r <= 20. At r = 20, n(20) = 13 and 40/pi = 12.73.

The method: the program counts the zeros k pi with |k pi| <= r directly.
"""

import math

from mhb.figlib import FULL, figure

R = 20.0


def n(r):
    return sum(1 for k in range(-20, 21) if abs(k * math.pi) <= r)


assert n(R) == 13 and round(2 * R / math.pi, 2) == 12.73
assert n(0.5) == 1 and n(math.pi + 0.01) == 3
JUMPS = [k * math.pi for k in range(1, 7)]
ALT = ("A graph over r from 0 to 20. A staircase starts at height 1 and goes up by 2 at pi, 2 pi and so on up to "
       "6 pi, where it reaches 13. A straight dashed line from the origin with slope 2/pi stays close to the "
       "staircase.")


@figure("n5-ent-counting", size=(FULL * 0.6, 1.65), aspect="auto", alt=ALT)
def counting(a):
    a.view(-1.0, 22.0, -1.2, 15.2)
    a.axes(0, 20.5, 0, 14.2, xlabel="r", ylabel="", xticks=JUMPS[:3] + [20],
           xticklabels=[r"\pi", r"2\pi", r"3\pi", "20"], yticks=[1, 5, 9, 13], over=0.6)
    xs = [0.0] + JUMPS + [R]
    for i in range(len(xs) - 1):
        h = n(xs[i] + 1e-9)
        a.segment((xs[i], h), (xs[i + 1], h), color="accent", width=1.1)
        if i > 0:
            a.point((xs[i], h), color="accent", r=1.2)
            a.point((xs[i], h - 2), color="accent", hollow=True, r=1.2)
    a.function(lambda r: 2 * r / math.pi, 0, R, n=2, color="ink", width=0.7, dash="dashed")
    a.label((R, 2 * R / math.pi), r"2r/\pi", pos="below right", size="scriptsize")
