"""S17, Chapter 3, fig:eo-odd (02-eo-odd.md).

y = x^3 - 3x, odd, with the pair (1, -2), (-1, 2) joined through the origin, and the roots 0, +-sqrt 3.
"""
import math

from mhb.figlib import WIDE, figure

f = lambda x: x ** 3 - 3 * x
assert f(1) == -2 and f(-1) == 2 and abs(f(math.sqrt(3))) < 1e-12


@figure("s17-eo-odd", size=(WIDE, 2.6), aspect="auto", alt="An S-shaped cubic curve through the origin with a high point at (-1, 2) and a low point at (1, -2); a dotted segment joins these two points through the origin.")
def odd(a):
    a.axes(-2.4, 2.4, -3.6, 3.6, xticks=[-2, -1, 1, 2], yticks=[-3, -2, -1, 1, 2, 3])
    a.function(f, -2.2, 2.2, color="ink", ymax=3.6)
    a.segment((-1, 2), (1, -2), color="muted", dash="dotted")
    a.point((-1, 2), "(-1, 2)", pos="above", color="accent", size="footnotesize")
    a.point((1, -2), "(1, -2)", pos="below", color="accent", size="footnotesize")
    a.point((0, 0), color="ink")
