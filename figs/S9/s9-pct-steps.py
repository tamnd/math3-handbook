"""S9, Chapter 6, fig:pct-steps. Finding 35 % of 60 in steps on a percent bar: 10 % is 6, so 30 % is 18; 5 % is half
of 10 %, which is 3; so 35 % is 18 + 3 = 21."""

from mhb.figlib import FULL, figure
from _s9 import percent_bar


@figure("s9-pct-steps", size=(FULL, 1.0), alt="A bar for 60 with ticks at 10, 20, 30, 35 and 100 percent over 6, 12, 18, 21 and 60; the first 35 percent is shaded.")
def steps(c):
    percent_bar(c, 60, 35, marks=(10, 20, 30, 35), length=10.0, size="small")
