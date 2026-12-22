"""N8, Chapter 6, fig:plch-opening. The square of the box and the square of its transform.

The box chi = 1 on [-1/2, 1/2] has chi^2 = chi, of area 1. Its transform is sin(pi xi)/(pi xi). The program
checks by Simpson's rule that the area under (sin(pi xi)/(pi xi))^2 over [-4, 4] is 0.9747, and that the area
over [-400, 400] is within 1/(pi^2 400) of 1, as the tail bound 2 int_R^oo 1/(pi^2 xi^2) gives.
"""

import math

from mhb.figlib import FULL, figure

PI = math.pi


def s2(x):
    return 1.0 if x == 0 else (math.sin(PI * x) / (PI * x)) ** 2


def simpson(f, a, b, m):
    h = (b - a) / m
    return (f(a) + f(b) + sum((4 if j % 2 else 2) * f(a + j * h) for j in range(1, m))) * h / 3


AREA = 2 * simpson(s2, 0, 4, 8000)
assert round(AREA, 4) == 0.9747
assert abs(2 * simpson(s2, 0, 400, 400000) - 1) < 1 / (PI * PI * 400)

ALT = ("Two panels. Left: the square of the box, equal to 1 on the interval from -1/2 to 1/2 and 0 outside, with "
       "its area 1 shaded. Right: the square of sin(pi xi)/(pi xi) on the interval from -4 to 4, a central hump of "
       "height 1 with zeros at the nonzero integers and small side lobes; the shaded area is 0.9747.")


@figure("n8-plch-opening", size=(FULL * 0.95, 1.9), panels=2, share=False, aspect="auto", alt=ALT)
def opening(left, right):
    left.axes(-1.2, 1.2, 0, 1.25, xlabel="x", ylabel="", xticks=[-0.5, 0, 0.5],
              xticklabels=[r"-\frac12", "0", r"\frac12"], yticks=[1], over=0.15, origin=(-1.2, 0))
    left.region([(-0.5, 0), (-0.5, 1), (0.5, 1), (0.5, 0)], color="accent")
    left.path([(-1.2, 0), (-0.5, 0), (-0.5, 1), (0.5, 1), (0.5, 0), (1.2, 0)], color="accent", width=1.0)
    left.label((0, 0.5), r"\chi^2", pos="center")
    right.axes(-4.3, 4.3, 0, 1.25, xlabel=r"\xi", ylabel="", xticks=[-4, -2, 0, 2, 4], yticks=[1], over=0.3,
               origin=(-4.3, 0))
    pts = [(-4 + 8 * i / 800, s2(-4 + 8 * i / 800)) for i in range(801)]
    right.region([(-4, 0)] + pts + [(4, 0)], color="accent")
    right.function(s2, -4, 4, n=800, color="accent", width=1.0)
    right.label((1.6, 0.55), r"\Big(\frac{\sin \pi\xi}{\pi\xi}\Big)^2", pos="right", size="scriptsize")
