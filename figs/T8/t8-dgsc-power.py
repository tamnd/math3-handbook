"""T8, Chapter 5, fig:dgsc-power. The graph of 2^x with points at fractions and at the square root of 2.

The program checks with integers that 2^(p/q) is a root of y^q - 2^p at each filled point, up to the rounding of the picture.
"""

from fractions import Fraction
from math import sqrt

from mhb.figlib import figure

FRAC = [Fraction(p, 3) for p in range(-4, 6)]
for x in FRAC:
    y = 2 ** float(x)
    assert abs(y ** x.denominator - 2.0 ** x.numerator) < 1e-12
Z = (sqrt(2), 2 ** sqrt(2))
assert f"{Z[1]:.5f}" == "2.66514" and all(float(x) != Z[0] for x in FRAC)

ALT = ("The graph of 2 to the x from x = -1.5 to 1.75. Ten filled points at the multiples of 1/3 from -4/3 to 5/3. One hollow "
       "point at the square root of 2 with the height 2.66514, with dashed lines to both axes.")


@figure("t8-dgsc-power", size=(4.4, 2.9), aspect="auto", alt=ALT)
def plot(c):
    c.view(-1.85, 2.1, -0.5, 3.75)
    c.axes(-1.55, 1.8, 0, 3.4, xlabel="x", ylabel="y", xticks=[-1, 1], yticks=[2], over=0.1)
    c.label((0, 1), "1", pos="below right", size="footnotesize")
    c.segment((Z[0], 0), Z, color="muted", width=0.5, dash="dashed")
    c.segment((0, Z[1]), Z, color="muted", width=0.5, dash="dashed")
    c.function(lambda x: 2 ** x, -1.5, 1.75, n=120, color="series1")
    for x in FRAC:
        c.point((float(x), 2 ** float(x)), color="series1", r=2)
    c.point(Z, color="series2", hollow=True, r=2.6)
    c.label((Z[0], 0), r"\sqrt2", pos="below", color="series2", size="footnotesize")
    c.label((0, Z[1]), r"2^{\sqrt2}", pos="left", color="series2", size="footnotesize")
