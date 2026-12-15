"""S19, Chapter 7, fig:wav-opening (index.md).

The wheel of Chapter 5: radius 10 m, centre 12 m above the ground, one turn in 8 minutes. The seat starts at the height of
the centre and the wheel turns counterclockwise, so after t minutes the height is h(t) = 12 + 10 sin(pi t / 4).
"""
import math

from mhb.figlib import figure


def h(t):
    return 12 + 10 * math.sin(math.pi * t / 4)


assert abs(h(0) - 12) < 1e-12 and abs(h(2) - 22) < 1e-12 and abs(h(6) - 2) < 1e-12
assert abs(h(10) - h(2)) < 1e-12                    # one turn takes 8 minutes


@figure("s19-wav-opening", size=(5.2, 2.0), aspect="auto", alt="Axes with the time t in minutes from 0 to 16 and the height h in metres from 0 to 24. The height of the seat starts at 12, rises to 22 at t = 2, falls to 2 at t = 6, returns to 12 at t = 8, and then repeats the same wave until t = 16. A dashed horizontal line marks the height 12 of the centre.")
def opening(k):
    k.axes(0, 16, 0, 24, xticks=(2, 4, 6, 8, 10, 12, 14, 16), yticks=(2, 12, 22), xlabel="t", ylabel="h", zero="0")
    k.segment((0, 12), (16, 12), color="muted", dash="dashed")
    k.function(h, 0, 16, color="accent")
    for t in (2, 6, 10, 14):
        k.point((t, h(t)), color="accent")
