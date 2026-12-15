"""S9, Chapter 1, fig:rat-concrete. A concrete mix of cement, sand and gravel in the ratio 1 : 2 : 3, and 12 buckets
in all. The 6 parts of the bars share the 12 buckets, so each box is 2 buckets: 2, 4 and 6."""

from mhb.figlib import FULL, figure
from _s9 import ratio_bars

PARTS = [("cement", 1), ("sand", 2), ("gravel", 3)]
TOTAL = 12


@figure("s9-rat-concrete", size=(FULL, 1.75), alt="Bars of 1, 2 and 3 boxes for cement, sand and gravel. Each box is 2 buckets, so the bars are 2, 4 and 6 buckets, and 12 in all.")
def concrete(c):
    n = sum(p for _, p in PARTS)
    assert TOTAL % n == 0
    box = TOTAL // n
    ratio_bars(c, PARTS, unit=0.85, unit_label=str(box), totals=[str(p * box) for _, p in PARTS],
               whole=f"{TOTAL}\\ \\text{{buckets}}")
    assert [p * box for _, p in PARTS] == [2, 4, 6]
