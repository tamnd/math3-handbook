"""S22, Chapter 2, fig:dst-shapes.

Three invented histograms with 10 classes of width 1, as percents: (a) symmetric with one peak, (b) skewed to the
right with a long right tail, (c) with two peaks. Each set of heights adds up to 100.
"""
from mhb.figlib import FULL, figure

from s22_dst_draw import bars

SHAPES = {
    "symmetric": [1, 3, 8, 14, 24, 24, 14, 8, 3, 1],
    "skewed to the right": [8, 22, 24, 17, 11, 7, 5, 3, 2, 1],
    "two peaks": [3, 12, 18, 10, 4, 5, 12, 20, 12, 4],
}
for h in SHAPES.values():
    assert sum(h) == 100
assert SHAPES["symmetric"] == SHAPES["symmetric"][::-1]


@figure("s22-dst-shapes", size=(FULL, 1.5), panels=3, aspect="auto", alt="Three small histograms. The first is symmetric, with one peak in the middle. The second rises fast to a peak on the left and falls slowly to the right, with a long right tail. The third has two peaks with a dip between them.")
def shapes(*cs):
    for c, (name, h) in zip(cs, SHAPES.items()):
        bars(c, list(range(11)), h)
        c.segment((-0.3, 0), (10.3, 0), width=0.5)
        c.segment((0, 26), (0.01, 26), color="white")
        c.caption = name
