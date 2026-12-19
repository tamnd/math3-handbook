"""S19, Chapter 7, fig:wav-shift (03-wav-shift.md).

The graph of y = 3 sin(2(x - pi/6)) + 1: midline y = 1, amplitude 3, period pi, phase shift pi/6. The point
(pi/6, 1) is where a wave starts, on the midline and going up; the next start is at pi/6 + pi.
"""
import math
from fractions import Fraction

from mhb.figlib import figure

from wav_draw import pi_axes


def f(x):
    return 3 * math.sin(2 * (x - math.pi / 6)) + 1


h, D, A, T = math.pi / 6, 1, 3, math.pi
assert abs(f(h) - D) < 1e-12 and abs(f(h + T) - D) < 1e-12
assert abs(f(h + T / 4) - (D + A)) < 1e-12 and abs(f(h + 3 * T / 4) - (D - A)) < 1e-12


@figure("s19-wav-shift", size=(5.0, 2.6), alt="The graph of y = 3 sin(2(x - pi over 6)) + 1 from 0 to 2 pi. A dashed horizontal line at the height 1 is the midline. The wave rises to 4 and falls to -2. A brace from the midline up to a highest point is labelled 3, the amplitude. A wave starts at x = pi over 6 on the midline, going up, and the next one starts pi later, at 7 pi over 6.")
def shift(k):
    pi_axes(k, 0, 2, -2.4, 4.4, step=Fraction(1, 6), yticks=(-2, 1, 4),
            show={Fraction(1, 6), Fraction(1, 2), Fraction(1), Fraction(7, 6), Fraction(3, 2), Fraction(2)}, pad=0.25)
    k.segment((0, D), (2 * math.pi, D), color="muted", dash="dashed")
    k.function(f, 0, 2 * math.pi, color="accent")
    k.point((h, D), color="ink")
    k.point((h + T, D), color="ink")
    top = h + T / 4
    k.segment((top, D), (top, D + A), color="muted", dash="dotted")
    # the brace stands next to the y-axis, where the wave leaves room for its label
    k.brace((0.12, D + A), (0.12, D), "3")
    k.label((2 * math.pi, D), "y = 1", pos="above", size="footnotesize")
