"""S9, Chapter 5, fig:dnl-steps. Why the pairs of a double number line are in one ratio. The step from 0 to 3 kg goes
with the step from 0 to 8; three equal steps give 9 kg and 24, and half a step gives 1.5 kg and 4. Hop arrows mark
the equal steps on both lines."""

from fractions import Fraction

from mhb.figlib import FULL, figure
from _s9 import double_line, hop

KG = [0, Fraction(3, 2), 3, 6, 9]
PRICE = [0, 4, 8, 16, 24]


@figure("s9-dnl-steps", size=(FULL, 1.9), alt="A double number line from 0 to 9 kg and 0 to 24, with three equal hops of 3 kg on top and three equal hops of 8 below, and a tick at 1.5 kg and 4, half a hop from the start.")
def steps(c):
    xs = double_line(c, KG, PRICE, length=9.5, names=("kg", "price"), gap=1.5)
    for i, j in ((0, 2), (2, 3), (3, 4)):
        hop(c, xs[i], xs[j], 0.75 + 0.45, r"+3", up=True, rise=0.45)
        hop(c, xs[i], xs[j], -0.75 - 0.45, r"+8", up=False, rise=0.45)
