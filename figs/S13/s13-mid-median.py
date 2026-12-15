"""S13, Chapter 3, fig:mid-median. The median of data in order: (a) with 7 values the middle value is the fourth;
(b) with 8 values the median is halfway between the fourth and the fifth."""

from mhb.figlib import FULL, figure
from _s13 import median, nf, table
from mid_data import EVEN, ODD


@figure("s13-mid-median", size=(FULL, 1.3), alt="Two rows of numbers in order. (a) 9, 11, 12, 14, 15, 18, 20: the middle box, 14, is shaded, and it is the median. (b) 9, 11, 12, 14, 15, 18, 20, 25: the boxes 14 and 15 are shaded, and the median is 14.5, halfway between them.")
def med(c):
    for i, (data, name) in enumerate([(ODD, "(a) 7 values"), (EVEN, "(b) 8 values")]):
        s = sorted(data)
        n = len(s)
        mid = {(0, n // 2)} if n % 2 else {(0, n // 2 - 1), (0, n // 2)}
        y = 1.1 - i * 0.65
        table(c, [[str(v) for v in s]], at=(1.0, y), cw=0.38, rh=0.32, head=False, shade=mid, size="small")
        c.text((0.9, y - 0.16), name, pos="left", size="footnotesize")
        c.label((1.0 + 8 * 0.38 + 0.15, y - 0.16), r"\text{median} = " + nf(median(data)), pos="right",
                size="small")
    assert median(ODD) == 14 and median(EVEN) == 14.5
