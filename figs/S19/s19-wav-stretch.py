"""S19, Chapter 7, fig:wav-stretch (02-wav-stretch.md).

(a) y = sin x (dashed) and y = 2 sin x: the amplitude doubles, the period stays 2*pi.
(b) y = sin x (dashed) and y = sin 2x: the period halves to pi, the amplitude stays 1.
"""
import math
from fractions import Fraction

from mhb.figlib import figure

from wav_draw import pi_axes

assert abs(2 * math.sin(math.pi / 2) - 2) < 1e-12
for i in range(50):
    x = i / 7
    assert abs(math.sin(2 * (x + math.pi)) - math.sin(2 * x)) < 1e-12


@figure("s19-wav-stretch", size=(5.2, 2.0), panels=2, alt="Two panels, each with the dashed graph of y = sin x from 0 to 2 pi. Left: the graph of y = 2 sin x, which rises to 2 and falls to -2, with the same zeros. Right: the graph of y = sin 2x, which stays between -1 and 1 and makes two full waves between 0 and 2 pi.")
def stretch(a, b):
    pi_axes(a, 0, 2, -2.3, 2.3, step=Fraction(1, 2), yticks=(-2, -1, 1, 2))
    a.function(math.sin, 0, 2 * math.pi, color="muted", dash="dashed")
    a.function(lambda x: 2 * math.sin(x), 0, 2 * math.pi, color="accent")
    a.label((3 * math.pi / 4, 2), "y = 2\\sin x", pos="right", size="footnotesize", color="accent")
    pi_axes(b, 0, 2, -2.3, 2.3, step=Fraction(1, 2), yticks=(-2, -1, 1, 2))
    b.function(math.sin, 0, 2 * math.pi, color="muted", dash="dashed")
    b.function(lambda x: math.sin(2 * x), 0, 2 * math.pi, color="accent")
    b.label((3 * math.pi / 4, 1.7), "y = \\sin 2x", pos="right", size="footnotesize", color="accent")
