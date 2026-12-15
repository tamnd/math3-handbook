"""S19, Chapter 8, fig:idn-fourth (04-idn-simplify.md).

The graph of y = sin^4 x + cos^4 x = 1 - 2 sin^2 x cos^2 x for 0 <= x <= 2*pi. It stays between 1/2 and 1, with the
period pi/2.
"""
import math
from fractions import Fraction

from mhb.figlib import figure

from wav_draw import pi_axes


def f(x):
    return math.sin(x) ** 4 + math.cos(x) ** 4


for i in range(200):
    x = i / 30
    s, c = math.sin(x), math.cos(x)
    assert abs(f(x) - (1 - 2 * s * s * c * c)) < 1e-12
    assert 0.5 - 1e-12 <= f(x) <= 1 + 1e-12
    assert abs(f(x + math.pi / 2) - f(x)) < 1e-12
assert abs(f(math.pi / 4) - 0.5) < 1e-12


@figure("s19-idn-fourth", size=(4.6, 1.9), aspect="auto", alt="The graph of y = sin to the fourth x plus cos to the fourth x from 0 to 2 pi. It is a wave between the dashed lines y = 1/2 and y = 1. It equals 1 at the multiples of pi over 2 and 1/2 halfway between them, at pi over 4, 3 pi over 4 and so on.")
def fourth(k):
    pi_axes(k, 0, 2, 0, 1.2, step=Fraction(1, 4), yticks=(0.5, 1),
            show={Fraction(1, 4), Fraction(1, 2), Fraction(1), Fraction(3, 2), Fraction(2)})
    k.segment((0, 0.5), (2 * math.pi, 0.5), color="muted", dash="dashed")
    k.segment((0, 1), (2 * math.pi, 1), color="muted", dash="dashed")
    k.function(f, 0, 2 * math.pi, color="accent")
