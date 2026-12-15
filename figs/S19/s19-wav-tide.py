"""S19, Chapter 7, fig:wav-tide (05-wav-models.md).

A model of the tide in a harbour: high water 4.6 m at 3:00, low water 0.8 m at 9:12, so half a period is 6.2 hours.
d(t) = 2.7 + 1.9 cos(pi (t - 3) / 6.2) for t hours after midnight.
"""
import math

from mhb.figlib import figure

A, D, T, h = 1.9, 2.7, 12.4, 3.0


def d(t):
    return D + A * math.cos(2 * math.pi * (t - h) / T)


assert abs(d(3) - 4.6) < 1e-12 and abs(d(9.2) - 0.8) < 1e-12 and abs(d(15.4) - 4.6) < 1e-12


@figure("s19-wav-tide", size=(5.0, 2.0), aspect="auto", alt="Axes with the time in hours after midnight from 0 to 24 and the depth of the water in metres from 0 to 5. The depth follows a wave: high water 4.6 m at 3 hours, low water 0.8 m at 9.2 hours, high water again at 15.4 hours and low water at 21.6 hours. A dashed horizontal line at 2.7 m marks the midline.")
def tide(k):
    k.axes(0, 24, 0, 5, xticks=(3, 6, 9, 12, 15, 18, 21, 24), yticks=(0.8, 2.7, 4.6), xlabel="t", ylabel="d", zero="0")
    k.segment((0, D), (24, D), color="muted", dash="dashed")
    k.function(d, 0, 24, color="accent")
    for t in (3, 9.2, 15.4, 21.6):
        k.point((t, d(t)), color="accent")
