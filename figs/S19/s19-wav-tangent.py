"""S19, Chapter 7, fig:wav-tangent (04-wav-tangent.md).

The graph of y = tan x for -3*pi/2 < x < 3*pi/2, cut at |y| = 4, with the asymptotes x = -pi/2 and x = pi/2 dashed
(and the ends x = +-3*pi/2). The pieces repeat with the period pi.
"""
import math
from fractions import Fraction

from mhb.figlib import figure

from wav_draw import pi_axes

Y = 4.0
d = math.atan(1 / Y)            # tan(pi/2 - d) = Y
assert abs(math.tan(math.pi / 2 - d) - Y) < 1e-9
for i in range(1, 30):
    x = -1.4 + i / 10
    assert abs(math.tan(x + math.pi) - math.tan(x)) < 1e-9


@figure("s19-wav-tangent", size=(4.4, 3.0), alt="The graph of y = tan x from -3 pi over 2 to 3 pi over 2. There are dashed vertical lines at -3 pi over 2, -pi over 2, pi over 2 and 3 pi over 2. Between two neighbouring dashed lines the graph is one increasing curve, which comes up from far below near the left line, passes through a multiple of pi on the x-axis, and rises high near the right line. The three curves are copies of each other.")
def tangent(k):
    pi_axes(k, Fraction(-3, 2), Fraction(3, 2), -Y, Y, step=Fraction(1, 2), yticks=(-3, -2, -1, 1, 2, 3), pad=0.3)
    for m in (-1, 0, 1):
        c = m * math.pi
        k.function(math.tan, c - math.pi / 2 + d, c + math.pi / 2 - d, color="accent")
    for m in (-3, -1, 1, 3):
        k.segment((m * math.pi / 2, -Y), (m * math.pi / 2, -0.75), color="muted", dash="dashed")
        k.segment((m * math.pi / 2, 0.25), (m * math.pi / 2, Y), color="muted", dash="dashed")
