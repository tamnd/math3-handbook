"""S13, Chapter 9, fig:tre-coin-die. The table of a coin and a die: 2 rows and 6 columns, 12 outcomes. The three
outcomes "a head and an even number" are shaded."""

from mhb.figlib import FULL, figure
from _s13 import table


@figure("s13-tre-coin-die", size=(FULL, 1.1), alt="A table with the coin, H and T, down the left and the die, 1 to 6, across the top. The twelve cells hold H1 to H6 and T1 to T6. The cells H2, H4 and H6 are shaded.")
def coin_die(c):
    rows = [["", *map(str, range(1, 7))]] + [[s] + [rf"\mathrm{{{t}}}{k}" for k in range(1, 7)]
                                               for s, t in ((r"\mathrm{H}", "H"), (r"\mathrm{T}", "T"))]
    shade = {(1, k) for k in (2, 4, 6)}
    table(c, rows, at=(0.6, 0.6), cw=0.6, rh=0.36, top=True, shade=shade)
    assert len(rows) - 1 == 2 and len(rows[0]) - 1 == 6 and len(shade) == 3
