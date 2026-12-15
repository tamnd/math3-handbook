"""S13, Chapter 3, fig:mid-shapes. The mean and the median for three shapes: (a) symmetric, they are equal;
(b) skewed to the right, the mean is larger; (c) skewed to the left, the mean is smaller."""

from mhb.figlib import FULL, figure
from _s13 import axis, dotplot, mean, median, nf
from mid_data import centre_mark

SYM = {1: 1, 2: 2, 3: 3, 4: 4, 5: 5, 6: 4, 7: 3, 8: 2, 9: 1}
RIGHT = {1: 3, 2: 5, 3: 4, 4: 3, 5: 2, 6: 1, 8: 1, 10: 1}
LEFT = {10 - v: k for v, k in RIGHT.items()}


@figure("s13-mid-shapes", size=(FULL, 2.0), alt="Three dot plots on scales from 0 to 10, each with the mean and the median marked. (a) Symmetric: the mean and the median are both 5. (b) Skewed to the right: the median is 3 and the mean is 3.55, to the right of it. (c) Skewed to the left: the mean is 6.45 and the median is 7, to the right of the mean.")
def shapes(c):
    for i, (name, freq) in enumerate([("(a) symmetric", SYM), ("(b) skewed to the right", RIGHT),
                                      ("(c) skewed to the left", LEFT)]):
        data = [v for v, k in freq.items() for _ in range(k)]
        X = axis(c, 0, 10, ux=0.14, step=1, every=5, at=(0.15 + i * 1.8, 0), over=0.1)
        dotplot(c, data, X, gap=0.12, r=1.4)
        c.text((X(5), -0.42), name, pos="below", size="footnotesize")
        a, m = mean(data), median(data)
        if a == m:
            centre_mark(c, X, m, 0.85, f"mean $=$ median $= {nf(m)}$", pos="above")
        else:
            lo, hi = sorted([(a, "mean"), (m, "median")])
            centre_mark(c, X, lo[0], 0.85, f"{lo[1]} ${nf(lo[0])}$", pos="above left")
            centre_mark(c, X, hi[0], 1.1, f"{hi[1]} ${nf(hi[0])}$", pos="above right")
    assert mean([v for v, k in RIGHT.items() for _ in range(k)]) > median([v for v, k in RIGHT.items() for _ in range(k)])
