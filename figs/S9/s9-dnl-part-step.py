"""S9, Chapter 5, fig:dnl-part-step. A value between two ticks. A car uses 6 L of fuel for every 100 km. For 250 km,
the trip is two and a half steps of 100 km, so the fuel is two and a half steps of 6 L, which is 15 L."""

from fractions import Fraction

from mhb.figlib import FULL, figure
from _s9 import double_line

KM = [0, 100, 200, 250, 300]
FUEL = [0, 6, 12, 15, 18]


@figure("s9-dnl-part-step", size=(FULL, 1.25), alt="A double number line of kilometres 0, 100, 200, 250 and 300 and litres 0, 6, 12, 15 and 18, with 250 km and 15 L marked halfway between 200 and 300.")
def part_step(c):
    double_line(c, KM, FUEL, length=9.0, names=("km", "fuel (L)"), marked=(3,))
    assert Fraction(250, 100) * 6 == 15
