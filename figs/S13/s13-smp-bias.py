"""S13, Chapter 6, fig:smp-bias. The reading times of the 60 pupils of grade 7. The 10 pupils Leo meets in the
library are filled dots: they lie mostly to the right, and their mean is far above the mean of all 60."""

from collections import Counter
from fractions import Fraction

from mhb.figlib import FULL, figure
from _s13 import axis, mean, median, nf
from mid_data import centre_mark
from smp_data import LIBRARY, READ


@figure("s13-smp-bias", size=(FULL, 1.9), alt="A dot plot of 60 reading times from 0 to 240 minutes, piled high between 0 and 100 and thin to the right. Ten dots are filled: the pupils in the library, at 45, 60, 90, 100, 120, 140, 160, 180, 210 and 240 minutes. Dashed lines mark the mean of all 60 pupils, 70, and the mean of the library pupils, 134.5.")
def bias(c):
    assert mean(READ) == 70 and median(READ) == 60 and mean(LIBRARY) == Fraction(269, 2)
    left = Counter(READ) - Counter(LIBRARY)
    assert sum(left.values()) == 50
    lib = Counter(LIBRARY)
    X = axis(c, 0, 250, ux=0.02, step=10, every=5, at=(0.1, 0.0), name="minutes of reading last week")
    gap = 0.13
    for v in sorted(set(READ)):
        k = 0
        for _ in range(left[v]):
            c.point((X(v), (k + 0.6) * gap), color="muted", r=1.7, hollow=True)
            k += 1
        for _ in range(lib[v]):
            c.point((X(v), (k + 0.6) * gap), color="accent", r=1.9)
            k += 1
    centre_mark(c, X, mean(READ), 1.0, f"mean of all ${nf(mean(READ))}$", pos="right")
    centre_mark(c, X, mean(LIBRARY), 1.0, f"mean in the library ${nf(mean(LIBRARY))}$", pos="right")
