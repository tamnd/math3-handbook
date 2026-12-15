"""S19, Chapter 8, fig:idn-sample (03-idn-proving.md).

The graphs of y = sin 2x (solid) and y = 2 sin x (dashed) for 0 <= x <= 2*pi. They agree at 0, pi and 2*pi, but not in
between: checking a few values does not prove an identity.
"""
import math
from fractions import Fraction

from mhb.figlib import figure

from wav_draw import pi_axes

for x in (0, math.pi, 2 * math.pi):
    assert abs(math.sin(2 * x) - 2 * math.sin(x)) < 1e-12
assert abs(math.sin(math.pi) - 0) < 1e-12 and abs(2 * math.sin(math.pi / 2) - 2) < 1e-12


@figure("s19-idn-sample", size=(4.6, 2.2), alt="The graphs of y = sin 2x, solid, and y = 2 sin x, dashed, from 0 to 2 pi. The dashed graph rises to 2 and falls to -2. The solid graph makes two waves between -1 and 1. The graphs meet on the x-axis at 0, pi and 2 pi, and nowhere else.")
def sample(k):
    pi_axes(k, 0, 2, -2.3, 2.3, step=Fraction(1, 2), yticks=(-2, -1, 1, 2))
    k.function(lambda x: 2 * math.sin(x), 0, 2 * math.pi, color="muted", dash="dashed")
    k.function(lambda x: math.sin(2 * x), 0, 2 * math.pi, color="accent")
