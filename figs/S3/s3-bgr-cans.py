"""S3, Chapter 10, fig:bgr-cans. Cans collected by four classes, with the title "Cans we collected": a bar graph on squared paper with a scale of fives from 0 to 50, and bars for 3A 35, 3B 50, 3C 20 and 3D 45, so 7, 10, 4 and 9 squares tall.

Method: bar_graph() of the kit with squares set and a step of 5. The code checks that each count is a whole number of squares, and 30 squares in all.
"""
from mhb.figlib import WIDE, figure
from mhb.figlib.school import kid

from s3kit import bar_graph, check

CANS = [35, 50, 20, 45]


ALT = ("A bar graph on squared paper titled Cans we collected. The scale on the left goes from 0 to 50 in fives, "
       "one square for each 5. The bars for 3A, 3B, 3C and 3D reach 35, 50, 20 and 45, so they are 7, 10, 4 and 9 "
       "squares tall.")


@figure("s3-bgr-cans", size=(WIDE, 2.5), alt=ALT)
def cans(c):
    kid(c)
    bar_graph(c, CANS, ["3A", "3B", "3C", "3D"], 5, 50, sh=0.3, squares=True, title="Cans we collected")
    check("whole squares", [n % 5 for n in CANS], [0, 0, 0, 0])
    check("squares in all", sum(n // 5 for n in CANS), 30)
