"""S13, Chapter 6, fig:smp-opening. The 600 pupils of Mai's school as 600 dots, and a random sample of 40 of them
as filled dots."""

from mhb.figlib import FULL, figure
from smp_data import SCHOOL, pick


@figure("s13-smp-opening", size=(FULL, 1.9), alt="600 small hollow dots in 15 rows of 40, one for each pupil of the school. 40 of them, scattered over the whole picture with no pattern, are filled: the pupils of the sample.")
def opening(c):
    cols, rows, d = 40, 15, 0.128
    assert cols * rows == SCHOOL
    sample = set(pick(SCHOOL, 40, 3))
    assert len(sample) == 40
    for k in range(SCHOOL):
        i, j = divmod(k, cols)
        p = (0.1 + j * d, 1.85 - i * d)
        if k in sample:
            c.point(p, color="accent", r=1.9)
        else:
            c.point(p, color="muted", r=1.1, hollow=True)
