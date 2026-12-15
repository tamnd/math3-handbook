"""S9, Chapter 7, fig:pch-discount. A discount of 30 % on a price of 50, on a percent bar: the customer pays 70 % of
the price, which is 35, and saves 30 %, which is 15."""

from mhb.figlib import FULL, figure
from _s9 import percent_bar


@figure("s9-pch-discount", size=(FULL, 1.0), alt="A bar for the price 50, shaded up to 70 percent over 35; the rest, from 70 to 100 percent, is the saving.")
def discount(c):
    percent_bar(c, 50, 70, marks=(70,), length=10.0)
    c.text((8.5, 0.3), "saving", size="small")
