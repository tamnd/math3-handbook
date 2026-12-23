"""T3, Chapter 10, fig:anls-farey. The 32 fractions with denominators up to 10 on a circle of length 1.

The program checks that the least distance on the circle is 1/90, and that only the pairs 1/10, 1/9 and 8/9, 9/10 have it."""

from fractions import Fraction
from math import cos, pi, sin

from _anls import farey
from mhb.figlib import FULL, figure

F = farey(10)
assert len(F) == 32
GAPS = [(b - a, a, b) for a, b in zip(F, F[1:] + [F[0] + 1])]
LEAST = min(g for g, _, _ in GAPS)
PAIRS = [(a, b) for g, a, b in GAPS if g == LEAST]
assert LEAST == Fraction(1, 90) and max(g for g, _, _ in GAPS) == Fraction(1, 10)
assert PAIRS == [(Fraction(1, 10), Fraction(1, 9)), (Fraction(8, 9), Fraction(9, 10))]
ALT = ("A circle with 32 dots of different sizes. The largest dots are at 0, on the right, and at one half, on the left. "
       "There are wide gaps on both sides of 0. The least distance is marked at two places with a thick arc: "
       "between one tenth and one ninth, and between eight ninths and nine tenths.")


def at(f, r=1.0):
    t = 2 * pi * float(f)
    return r * cos(t), r * sin(t)


def name(f):
    return "0" if f == 1 else rf"\frac{{{f.numerator}}}{{{f.denominator}}}"


@figure("t3-anls-farey", size=(FULL * 0.62, 3.1), alt=ALT)
def circle(c):
    c.circle((0, 0), 1, color="muted", width=0.5)
    for a, b in PAIRS:
        c.arc((0, 0), 1, 360 * float(a), 360 * float(b), color="accent", width=3.0)
    for f in F:
        q = f.denominator
        c.point(at(f), r=1.0 + 2.6 / q)
        if q <= 5:
            c.label(at(f), name(f), pos=360 * float(f), size="small", gap=5)
    for f in PAIRS[0] + PAIRS[1]:
        turn = {Fraction(1, 10): -14, Fraction(1, 9): 16, Fraction(8, 9): -16, Fraction(9, 10): 14}[f]
        c.label(at(f), name(f), pos=360 * float(f) + turn * 3, size="footnotesize", gap=4, color="accent")
