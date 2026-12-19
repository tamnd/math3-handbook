"""S19, Chapter 6, fig:rad-special (01-rad-radian.md).

The unit circle with the points of the angles 0, pi/6, pi/4, pi/3, pi/2, ..., in radians. The multiples of pi/6 and
pi/4 between 0 and 2*pi: 16 points.
"""
import math
from fractions import Fraction

from mhb.figlib import figure

from uci_draw import P

fr = sorted({Fraction(k, 6) for k in range(12)} | {Fraction(k, 4) for k in range(8)})
assert len(fr) == 16


def tex(f):
    if f == 0:
        return "0"
    n, d = f.numerator, f.denominator
    top = "\\pi" if n == 1 else f"{n}\\pi"
    return top if d == 1 else f"\\frac{{{top}}}{{{d}}}"


@figure("s19-rad-special", size=(3.2, 3.1), alt="The unit circle with 16 points marked on it. Each point is labelled with its angle in radians: 0, pi over 6, pi over 4, pi over 3, pi over 2, 2 pi over 3, 3 pi over 4, 5 pi over 6, pi, and so on round the circle up to 11 pi over 6.")
def special(k):
    k.axes(-1.25, 1.25, -1.25, 1.25, xticks=(), yticks=(), zero="")
    k.circle((0, 0), 1.0, color="muted")
    for f in fr:
        d = float(f) * 180
        p = P(d)
        k.point(p, color="accent")
        if f.denominator == 4:
            k.segment((0, 0), p, color="light")
        if d % 90:
            k.label(P(d, 1.17), tex(f), pos="center", size="scriptsize")
        else:
            # an axis runs through the point, so the label goes to one side of it
            k.label(p, tex(f), pos=d + 35, size="scriptsize")
