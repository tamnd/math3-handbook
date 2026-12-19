"""S24, Chapter 1, fig:twf-waves (03-twf-waves.md, prop:twf-shift).

y = sin x (accent) and y = cos x (ink) for -2 pi <= x <= 2 pi. A bracket below the sine marks one period, from 0
to 2 pi. The arrow at the top shows the shift: the top of the cosine at x = 0 is the top of the sine at x = pi/2
moved pi/2 to the left, as cos x = sin(x + pi/2) says.
"""
import math

from mhb.figlib import FULL, figure

PI = math.pi
assert all(math.isclose(math.cos(x), math.sin(x + PI / 2)) for x in (-2.0, 0.4, 3.1, 5.0))
assert math.isclose(math.sin(PI / 2), 1) and abs(math.sin(2 * PI)) < 1e-12

ALT = ("Two waves between -1 and 1 over the interval from -2 pi to 2 pi. The sine wave passes through the origin; "
       "the cosine wave has a top at (0, 1). A short arrow goes from the top of the sine at pi over 2 to the top "
       "of the cosine at 0, showing a shift of pi over 2 to the left. A bracket under the x-axis from 0 to 2 pi is "
       "labelled period 2 pi.")


@figure("s24-twf-waves", size=(FULL, 1.9), aspect="auto", alt=ALT)
def waves(c):
    c.view(-6.9, 7.9, -1.9, 1.75)
    ticks = [-2 * PI, -PI, PI / 2, PI, 2 * PI]
    c.axes(-2 * PI - 0.2, 2 * PI + 0.9, -1.2, 1.2, xticks=ticks, xticklabels=[""] * 5, yticks=[-1, 1],
           yticklabels=["-1", ""], zero="")
    # each number goes to the side of its tick that the curves leave free
    for x, t, pos in zip([*ticks, 0], [r"-2\pi", r"-\pi", r"\tfrac{\pi}{2}", r"\pi", r"2\pi", "0"],
                         ["below", "below left", "below left", "below left", "below right", "below right"]):
        c.label((x, 0), t, pos=pos, size="footnotesize", gap=2.6)
    c.label((0, 1), "1", pos="above left", size="footnotesize", gap=2.6)
    c.function(math.cos, -2 * PI, 2 * PI, n=300, color="ink", width=1.0)
    c.function(math.sin, -2 * PI, 2 * PI, n=300, color="accent")
    c.arrow((PI / 2, 1.1), (0.1, 1.1), color="muted", width=0.6)
    c.brace((2 * PI, -1.35), (0, -1.35), label=r"\text{period } 2\pi", size="footnotesize")
    c.label((-1.5 * PI, 1), r"y = \sin x", pos="above", size="footnotesize", color="accent")
    c.label((2 * PI, 1), r"y = \cos x", pos="above left", size="footnotesize")
