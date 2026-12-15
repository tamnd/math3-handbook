"""S9, Chapter 6, fig:pct-over. A percent above 100: 130 % is one full 100-square and 30 cells of a second one."""

from mhb.figlib import FULL, figure
from _s9 import hundred_grid


@figure("s9-pct-over", size=(FULL, 1.5), panels=2, alt="One square of 100 cells, all shaded, next to a second square with 30 cells shaded: together 130 percent.")
def over(a, b):
    hundred_grid(a, 100, cell=0.26)
    a.caption = r"$100\,\%$"
    hundred_grid(b, 30, cell=0.26)
    b.caption = r"$30\,\%$ more"
