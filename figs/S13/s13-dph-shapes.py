"""S13, Chapter 2, fig:dph-shapes. Three shapes of data: (a) symmetric with one peak; (b) skewed to the right,
with a long tail of large values; (c) two clusters with a gap between them."""

from mhb.figlib import FULL, figure
from _s13 import axis, dotplot

SHAPES = [("(a) symmetric", {1: 1, 2: 2, 3: 3, 4: 4, 5: 5, 6: 4, 7: 3, 8: 2, 9: 1}),
          ("(b) skewed to the right", {1: 6, 2: 7, 3: 5, 4: 3, 5: 2, 6: 1, 7: 1, 9: 1}),
          ("(c) two clusters", {1: 2, 2: 4, 3: 3, 4: 1, 7: 1, 8: 3, 9: 4, 10: 2})]


@figure("s13-dph-shapes", size=(FULL, 1.9), alt="Three dot plots. (a) The columns rise from 1 dot to 5 dots in the middle and fall back to 1, the same on both sides. (b) The tallest columns are on the left, and a few single dots trail off to the right. (c) Two groups of columns, from 1 to 4 and from 7 to 10, with nothing at 5 and 6.")
def shapes(c):
    for i, (name, freq) in enumerate(SHAPES):
        data = [v for v, k in freq.items() for _ in range(k)]
        X = axis(c, 0, 10, ux=0.15, step=1, every=5, at=(i * 1.85, 0))
        dotplot(c, data, X, gap=0.14, r=1.5)
        c.text((X(5), -0.45), name, pos="below", size="footnotesize")
    a = SHAPES[0][1]
    assert all(a[5 - k] == a[5 + k] for k in range(1, 5))
    b = SHAPES[2][1]
    assert 5 not in b and 6 not in b
