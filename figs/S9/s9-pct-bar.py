"""S9, Chapter 6, fig:pct-bar. The percent bar of a bag of 240 g of rice: 0 % to 100 % over the bar, 0 to 240 g
under it. 10 % is 24 g and 30 % is 72 g."""

from mhb.figlib import FULL, figure
from _s9 import percent_bar


@figure("s9-pct-bar", size=(FULL, 1.0), alt="A bar for 240 grams with 0 to 100 percent above it; the first 30 percent is shaded, with 10 percent over 24 and 30 percent over 72.")
def bar(c):
    percent_bar(c, 240, 30, marks=(10, 30), length=10.0)
