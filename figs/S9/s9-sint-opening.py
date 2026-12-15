"""S9, Chapter 8, fig:sint-opening. 2000 in a bank at 5 % a year, simple interest: each year adds the same 100, so
the columns for years 0 to 4 grow by equal steps, 2000, 2100, 2200, 2300, 2400. The grey principal is cut short
(break mark); the blocks of interest are to scale with each other."""

from mhb.figlib import FULL, figure
from s9kit_sint import INTEREST, PRINCIPAL, stack


@figure("s9-sint-opening", size=(FULL, 2.4), alt="Five columns for years 0 to 4. Each has a grey block of 2000 and 0 to 4 blocks of 100 on top, for totals 2000, 2100, 2200, 2300 and 2400.")
def opening(c):
    assert 2000 * 5 // 100 == 100
    for t in range(5):
        parts = [(2.0, PRINCIPAL, "2000")] + [(0.45, INTEREST, "100")] * t
        stack(c, 1.7 * t, parts, w=1.0, top=str(2000 + 100 * t), below=f"year {t}", cut=True)
    c.text((8.6, 2.6), "the same 100", pos="right", size="small")
    c.text((8.6, 2.2), "every year", pos="right", size="small")
