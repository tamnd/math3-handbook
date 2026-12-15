"""S9, Chapter 3, fig:urt-paint-table. The unitary method in a ratio table: 4 litres of paint cover 30 square metres;
divide by 4 to get 7.5 square metres for 1 litre; multiply by 10 to get 75 square metres for 10 litres."""

from fractions import Fraction

from mhb.figlib import FULL, figure
from _s9 import ratio_table

COLS = [(4, 30), (1, Fraction(15, 2)), (10, 75)]


@figure("s9-urt-paint-table", size=(FULL, 1.6), alt="A ratio table of litres and square metres: 4 and 30, then 1 and 7.5 after dividing by 4, then 10 and 75 after multiplying by 10.")
def paint(c):
    ratio_table(c, ["paint (L)", r"wall (m$^2$)"], COLS, cell=(1.4, 0.7), name_w=2.4, marked=(1,),
                ops_top=[(0, 1, r"\div 4"), (1, 2, r"\times 10")])
