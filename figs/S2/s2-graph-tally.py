"""S2, Chapter 12, fig:pic-tally. The tally chart of the fruits of Kim's class: apple 7, banana 5, orange 3, grapes 6.

Method: tally_chart() of the chapter helper s2graph, with the tally marks of the school kit. The code checks the total 21.
"""
from mhb.figlib import WIDE, figure
from mhb.figlib.school import kid

from s2graph import tally_chart
from s2kit import check

ROWS = (("apple", 7), ("banana", 5), ("orange", 3), ("grapes", 6))


@figure("s2-graph-tally", size=(WIDE, 2.0))
def chart(c):
    kid(c)
    check("total", sum(k for _, k in ROWS), 21)
    tally_chart(c, ROWS, head=("Fruit", "Tally", "Number"))
