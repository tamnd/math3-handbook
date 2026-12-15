"""S18, Chapter 8, fig:logl-digits (02-logl-quotient-power.md).

The number of digits of 2^n for n = 1..40 (dots), between the lines y = n log 2 and y = n log 2 + 1.
"""
import math

from mhb.figlib import FULL, figure

L2 = math.log10(2)
D = [(n, len(str(2 ** n))) for n in range(1, 41)]
assert all(d == math.floor(n * L2) + 1 for n, d in D)
assert all(n * L2 < d <= n * L2 + 1 for n, d in D) and D[-1][1] == 13


@figure("s18-logl-digits", size=(FULL * 0.85, 1.8), aspect="auto", alt="Forty dots that climb a stair from 1 digit at n = 1 to 13 digits at n = 40. Each step is 3 or 4 dots long. The dots lie between two parallel dashed lines, y = n log 2 and y = n log 2 + 1.")
def fig(c):
    c.axes(0, 41, 0, 14, xlabel="n", ylabel="", xticks=[10, 20, 30, 40], yticks=[2, 4, 6, 8, 10, 12])
    c.function(lambda n: n * L2, 0, 41, color="muted", dash="dashed")
    c.function(lambda n: n * L2 + 1, 0, 41, color="muted", dash="dashed")
    c.points(D, color="series1", r=1.3)
    c.label((34, 34 * L2), r"y = n \log 2", pos="below right", color="muted", size="scriptsize")
    c.label((20, 20 * L2 + 1), r"y = n \log 2 + 1", pos="above left", color="muted", size="scriptsize")
    c.text((1, 13.5), "digits of $2^n$", pos="right", size="footnotesize", color="series1")
