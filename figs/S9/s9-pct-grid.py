"""S9, Chapter 6, fig:pct-grid. Percents as cells of a 100-square: 37 %, 5 % and 100 %."""

from mhb.figlib import FULL, figure
from _s9 import hundred_grid


@figure("s9-pct-grid", size=(FULL, 1.6), panels=3, alt="Three squares of 100 cells with 37, 5 and 100 cells shaded.")
def grid(a, b, c):
    for cv, n in ((a, 37), (b, 5), (c, 100)):
        hundred_grid(cv, n, cell=0.26)
        cv.caption = f"${n}\\,\\%$: {n} cells of 100"
