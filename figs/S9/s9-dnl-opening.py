"""S9, Chapter 5, fig:dnl-opening. The question of the chapter: 3 kg of rice cost 8; what do 4.5 kg cost? A double
number line with kilograms on top and the price below. The ticks at 1.5 kg steps line up with steps of 4 in price,
and the price at 4.5 kg is the unknown."""

from fractions import Fraction

from mhb.figlib import FULL, figure
from _s9 import double_line

KG = [0, Fraction(3, 2), 3, Fraction(9, 2)]
PRICE = [0, 4, 8, 12]


@figure("s9-dnl-opening", size=(FULL, 1.25), alt="A double number line with kilograms 0, 3 and 4.5 on top and prices 0, 8 and a question mark below; both lines have a tick without a number halfway from 0 to 3.")
def opening(c):
    double_line(c, KG, PRICE, length=9.0, names=("kg", "price"), marked=(2,),
                bottom_labels=["0", "", "8", "?"], top_labels=["0", "", "3", "4.5"])
    assert PRICE[3] == 12
