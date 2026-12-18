"""A5, Chapter 1, fig:fext-opening. The pairs (a, b) with |a|, |b| <= 3, and the real numbers a + b sqrt 2.

Left: the 49 pairs as a grid. Right: their images a + b sqrt 2 on the real line. The program checks that the 49
numbers are pairwise different, which holds because sqrt 2 is irrational, and marks three pairs in both panels.
"""

import math

from mhb.figlib import FULL, figure

R2 = math.sqrt(2)
PAIRS = [(a, b) for a in range(-3, 4) for b in range(-3, 4)]
VALS = sorted(a + b * R2 for a, b in PAIRS)
assert all(y - x > 1e-3 for x, y in zip(VALS, VALS[1:]))   # 49 different numbers
MARK = {(1, 1): "series1", (-1, 1): "series2", (3, -2): "series3"}
NAMES = {(1, 1): r"1+\sqrt{2}", (-1, 1): r"-1+\sqrt{2}", (3, -2): r"3-2\sqrt{2}"}

HIGH = {(1, 1): 0.9, (-1, 1): 1.7, (3, -2): 1.7}
SIDE = {(1, 1): "right", (-1, 1): "right", (3, -2): "left"}

ALT = ("Left: a seven by seven grid of dots, the pairs of integers a and b from minus 3 to 3, with three dots "
       "coloured. Right: the real line from about minus 7 to 7 with 49 dots, the numbers a plus b root 2, no two at "
       "the same place; the three coloured dots are 1 plus root 2, minus 1 plus root 2 and 3 minus 2 root 2.")


@figure("a5-fext-opening", size=(FULL, 2.3), panels=2, ratios=(1, 2.1), share=False, alt=ALT)
def opening(a, b):
    a.axes(-3.4, 4.0, -3.4, 4.0, xlabel="a", ylabel="b", xticks=(-3, 3), yticks=(-3, 3),
           yticklabels=("", ""), zero="")
    # The b ticks are labelled outside the grid: beside the axis, the label -3 ran into a dot of the bottom row.
    for y, side in ((-3, "below right"), (3, "above right")):
        a.label((0, y), str(y), pos=side, size="footnotesize", gap=2.6)
    for p in PAIRS:
        if p in MARK:
            a.point(p, color=MARK[p], r=2.6)
        else:
            a.point(p, color="muted", r=1.2)
    a.caption = r"pairs $(a, b)$"
    b.number_line(-7, 7, step=1, every=7)
    for p in PAIRS:
        x = p[0] + p[1] * R2
        if p in MARK:
            continue
        b.point((x, 0), color="muted", r=1.2)
    for k, (p, col) in enumerate(MARK.items()):
        x = p[0] + p[1] * R2
        b.point((x, 0), color=col, r=2.6)
        b.segment((x, 0.15), (x, HIGH[p]), color=col, width=0.5)
        b.label((x, HIGH[p]), NAMES[p], pos=SIDE[p], color=col, size="footnotesize")
    b.caption = r"the numbers $a + b\sqrt{2}$"
