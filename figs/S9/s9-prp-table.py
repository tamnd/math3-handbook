"""S9, Chapter 9, fig:prp-table. The table test: a ratio table of the mass and the price of apples, with the value
price / mass under each column; it is 4 in every column."""

from mhb.figlib import FULL, figure
from _s9 import ratio_table
from s9kit_prp import values_under

PAIRS = [(1, 4), (2, 8), (3, 12), (5, 20)]


@figure("s9-prp-table", size=(FULL, 1.3), alt="A ratio table: mass 1, 2, 3, 5 kg over price 4, 8, 12, 20. Under the columns: 4 divided by 1 is 4, 8 divided by 2 is 4, 12 divided by 3 is 4, 20 divided by 5 is 4.")
def table(c):
    xs = ratio_table(c, ["mass (kg)", "price"], PAIRS, cell=(2.0, 0.7), name_w=2.4)
    values_under(c, xs, PAIRS, -0.05, color="accent")
