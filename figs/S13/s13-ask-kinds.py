"""S13, Chapter 1, fig:ask-kinds. A table of data about six pupils. Each row is one pupil, and each column is one
question. The heads of the columns with categorical data are tinted, the heads of the numerical ones are white."""

from mhb.figlib import FULL, figure
from _s13 import table

HEAD = [r"\text{pupil}", r"\text{way}", r"\text{minutes}", r"\text{siblings}", r"\text{month}", r"\text{shoe}"]
ROWS = [["Mai", "walk", 12, 1, "May", 36],
        ["Leo", "bus", 25, 2, "Jan", 38],
        ["Kim", "walk", 8, 0, "Oct", 35],
        ["Ben", "car", 15, 3, "May", 39],
        ["Sam", "bicycle", 10, 1, "Mar", 37],
        ["Minh", "bus", 30, 0, "Dec", 38]]
CATEGORICAL = {1, 4}


@figure("s13-ask-kinds", size=(FULL, 2.4), alt="A table with six rows, one for each of Mai, Leo, Kim, Ben, Sam and Minh, and five columns: the way to school, the minutes to school, the number of brothers and sisters, the month of birth and the shoe size. The heads of the columns for the way and the month are shaded.")
def kinds(c):
    rows = [HEAD] + [[r"\text{" + str(v) + "}" if isinstance(v, str) else str(v) for v in r] for r in ROWS]
    assert all(isinstance(r[j], str) for r in ROWS for j in CATEGORICAL)
    assert all(isinstance(r[j], int) for r in ROWS for j in (2, 3, 5))
    table(c, rows, cw=0.82, rh=0.33, first=0.9, size="footnotesize", head=False, shade={(0, j) for j in CATEGORICAL})
