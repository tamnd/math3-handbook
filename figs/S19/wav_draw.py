"""Helpers for the figures of S19, Chapter 7: axes with ticks at multiples of pi/2 and their labels."""
import math
from fractions import Fraction


def pi_label(f):
    """The TeX label of the number f*pi, for a fraction f."""
    f = Fraction(f)
    if f == 0:
        return "0"
    sign = "-" if f < 0 else ""
    n, d = abs(f.numerator), f.denominator
    top = "\\pi" if n == 1 else f"{n}\\pi"
    return sign + (top if d == 1 else f"\\frac{{{top}}}{{{d}}}")


def pi_axes(a, lo, hi, y0, y1, step=Fraction(1, 2), yticks=(-1, 1), label_every=1, xlabel="x", ylabel="y", show=None,
            pad=0.3):
    """Axes from lo*pi to hi*pi (lo, hi fractions) with ticks at the multiples of step*pi.

    Only the ticks in show (fractions of pi) get a label, if show is given; pad widens the x-range at both ends.
    The numbers and the letters are on white boxes, as the curves run through them.
    """
    ks = []
    k = Fraction(lo)
    while k <= Fraction(hi):
        ks.append(k)
        k += Fraction(step)
    xt = [float(k) * math.pi for k in ks]
    labels = [pi_label(k) if (i % label_every == 0 and k != 0 and (show is None or k in show)) else ""
              for i, k in enumerate(ks)]
    a.axes(float(lo) * math.pi - pad, float(hi) * math.pi + pad, y0, y1, xticks=xt, yticks=yticks, xticklabels=labels,
           zero="0", xlabel=xlabel, ylabel=ylabel, halo=True)   # the curves run through the numbers
