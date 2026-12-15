"""S19, Chapter 7, fig:wav-cosine (01-wav-graphs.md).

The graphs of y = sin x (dashed) and y = cos x (solid) for -2*pi <= x <= 5*pi/2. The cosine graph is the sine graph moved
pi/2 to the left: cos x = sin(x + pi/2).
"""
import math
from fractions import Fraction

from mhb.figlib import figure

from wav_draw import pi_axes

for i in range(-60, 61):
    x = i / 10
    assert abs(math.cos(x) - math.sin(x + math.pi / 2)) < 1e-12


@figure("s19-wav-cosine", size=(5.2, 1.6), alt="The graphs of y = sin x, dashed, and y = cos x, solid, from -2 pi to 5 pi over 2. The cosine graph has the same shape as the sine graph. It is moved pi over 2 to the left, so it has its highest point at 0 and is symmetric in the y-axis. An arrow of length pi over 2 goes from the highest point of the sine graph at 5 pi over 2 to the highest point of the cosine graph at 2 pi.")
def cosine(k):
    pi_axes(k, -2, Fraction(5, 2), -1.3, 1.3, step=Fraction(1, 2))
    k.function(math.sin, -2 * math.pi, 2.5 * math.pi, color="muted", dash="dashed")
    k.function(math.cos, -2 * math.pi, 2.5 * math.pi, color="accent")
    k.arrow((math.pi / 2 + 2 * math.pi, 1.12), (2 * math.pi + 0.05, 1.12), color="ink")
    k.label((math.pi / 4 + 2 * math.pi, 1.12), "\\frac{\\pi}{2}", pos="above", size="scriptsize")
