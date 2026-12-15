"""S9, Chapter 6, fig:pct-what. What percent is 18 of 24? The bar is 24 long; 6 is a quarter of 24, so 18 is three
quarters, which is 75 %."""

from mhb.figlib import FULL, figure
from _s9 import percent_bar


@figure("s9-pct-what", size=(FULL, 1.0), alt="A bar for 24 with ticks at 25, 50 and 75 percent over 6, 12 and 18; the part up to 18 is shaded and its percent is unknown.")
def what(c):
    percent_bar(c, 24, 75, marks=(25, 50, 75), length=10.0, pct_labels={75: "?"})
