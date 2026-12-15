"""S9, Chapter 5, fig:dnl-speed. Speeds in km/h and in m/s. 36 km/h is 36,000 m in 3600 s, which is 10 m/s, so the
conversion factor is 3.6: the pairs (18, 5), (36, 10), (54, 15), (72, 20) and (90, 25) line up."""

from fractions import Fraction

from mhb.figlib import FULL, figure
from _s9 import double_line

KMH = [0, 18, 36, 54, 72, 90]
MS = [0, 5, 10, 15, 20, 25]


@figure("s9-dnl-speed", size=(FULL, 1.25), alt="A double number line with speeds 0, 18, 36, 54, 72 and 90 km/h on top and 0, 5, 10, 15, 20 and 25 m/s below.")
def speed(c):
    double_line(c, KMH, MS, length=9.0, names=("km/h", "m/s"), marked=(2,))
    assert Fraction(36 * 1000, 3600) == 10
    assert all(Fraction(a, b) == Fraction(18, 5) for a, b in zip(KMH[1:], MS[1:]))
