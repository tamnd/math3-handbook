"""S2, Chapter 3, fig:head-opening. Kim's shells in boxes of ten: (a) 3 full boxes, 8 shells in the fourth box, and 5 new shells (white); (b) 2 of the new shells fill the fourth box, and the other 3 go in a new box: 43.

Method: ten_frame() of the school kit for each box, a counter for each shell; in (a) the 5 new counters are rings beside the boxes, in (b) the last 2 counters of the fourth box and the 3 of the fifth are rings. The code counts 38 + 5 in (a) and 43 in (b).
"""
from mhb.figlib import FULL, figure
from mhb.figlib.school import counter, kid, ten_frame

from s2kit import check

CELL = 0.5
STEP = 5 * CELL + 0.3
WIDTH = 5 * STEP


ALT = ("Boxes of ten for shells, each with 2 rows of 5 spaces. (a) 38 and 5 more: 3 full boxes, a fourth box with 8 "
       "shells and 2 empty spaces, and 5 new white shells beside it. (b) 40 and 3 more, 43: 4 full boxes, the last "
       "2 shells of the fourth box white, and a fifth box with 3 white shells.")


@figure("s2-head-opening", size=(FULL, 2.2), panels=2, cols=1, alt=ALT)
def opening(a, b):
    kid(a)
    kid(b)
    n = 0
    for k, m in enumerate((10, 10, 10, 8)):
        n += len(ten_frame(a, m, at=(k * STEP, 0), cell=CELL))
    for i in range(5):
        counter(a, (4 * STEP + 0.3 + (i % 3) * 0.45, -0.3 - (i // 3) * 0.45), 0.17, "ring")
    check("shells", n + 5, 43)
    a.path([(0, 0), (WIDTH, 0)], color=None)
    a.caption = "38 and 5 more"
    n = 0
    for k, (m, s) in enumerate(((10, 0), (10, 0), (10, 0), (10, 2), (3, 3))):
        n += len(ten_frame(b, m, at=(k * STEP, 0), cell=CELL, second=s))
    check("shells after", n, 43)
    b.path([(0, 0), (WIDTH, 0)], color=None)
    b.caption = "40 and 3 more: 43"
