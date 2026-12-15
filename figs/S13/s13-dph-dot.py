"""S13, Chapter 2, fig:dph-dot. The number of books that 24 pupils read last month: a dot plot and the frequency
table of the same data."""

from mhb.figlib import figure
from _s13 import axis, dotplot, table
from dph_data import BOOKS


@figure("s13-dph-dot", size=(4.8, 1.8), alt="Left: a dot plot on a scale from 0 to 6 books. The columns have 2, 5, 7, 4, 3, 2 and 1 dots. Right: a frequency table with the same numbers, and the total 24.")
def dot(c):
    data = [v for v, k in BOOKS.items() for _ in range(k)]
    assert len(data) == 24
    X = axis(c, 0, 6, ux=0.38, name="books read")
    dotplot(c, data, X, gap=0.17, r=2.0)
    rows = [[r"\text{books}", r"\text{pupils}"]] + [[str(v), str(k)] for v, k in BOOKS.items()] + [[r"\text{total}", "24"]]
    table(c, rows, at=(3.3, 1.5), cw=0.75, rh=0.19, first=0.75, size="scriptsize", top=True)
