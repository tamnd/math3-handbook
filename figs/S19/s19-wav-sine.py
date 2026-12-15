"""S19, Chapter 7, fig:wav-sine (01-wav-graphs.md).

The graph of y = sin x for -2*pi <= x <= 2*pi. It crosses the x-axis at the multiples of pi, reaches 1 at pi/2 - 2*pi
and pi/2, and -1 at -pi/2 and 3*pi/2.
"""
import math
from fractions import Fraction

from mhb.figlib import figure

from wav_draw import pi_axes

for k in range(-2, 3):
    assert abs(math.sin(k * math.pi)) < 1e-12
assert abs(math.sin(math.pi / 2) - 1) < 1e-12 and abs(math.sin(-math.pi / 2) + 1) < 1e-12


@figure("s19-wav-sine", size=(5.2, 1.6), alt="The graph of y = sin x from -2 pi to 2 pi, a wave between the heights -1 and 1. It passes through the origin going up, has its highest points at -3 pi over 2 and pi over 2, its lowest points at -pi over 2 and 3 pi over 2, and crosses the x-axis at every multiple of pi.")
def sine(k):
    pi_axes(k, -2, 2, -1.3, 1.3, step=Fraction(1, 2))
    k.function(math.sin, -2 * math.pi, 2 * math.pi, color="accent")
