"""S20, Chapter 6, fig:sig-split (03-sig-rules.md).

A staircase of 12 columns, column k of height k (one unit drawn 0.2 high). Columns 1 to 4 are light, 5 to 12 dark.
Braces below give the two parts: 1 + ... + 4 = 10 and 5 + ... + 12 = 78 - 10 = 68.
"""
from mhb.figlib import FULL, figure

H = 0.2
assert sum(range(1, 5)) == 10 and sum(range(1, 13)) == 78 and sum(range(5, 13)) == 68 == 78 - 10


@figure("s20-sig-split", size=(FULL * 0.85, 2.4), alt="A staircase of 12 columns with the heights 1 to 12. The first four columns are light and add up to 10. The other eight columns, with the heights 5 to 12, are dark and add up to 68. The whole staircase is 78.")
def split(c):
    for k in range(1, 13):
        x = 0.5 * (k - 1)
        c.region([(x, 0), (x + 0.5, 0), (x + 0.5, k * H), (x, k * H)], color="accent",
                 k=0.88 if k <= 4 else 0.45, edge="ink", width=0.5)
    c.brace((2.0, -0.1), (0.0, -0.1), r"\sum_{k=1}^{4} k = 10", size="small")
    c.brace((6.0, -0.1), (2.0, -0.1), r"\sum_{k=5}^{12} k = 78 - 10 = 68", size="small")
    c.label((0.2, 2.2), r"\sum_{k=1}^{12} k = 78", pos="right", size="small")
