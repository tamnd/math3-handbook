"""S3, Chapter 10, fig:bgr-books. Books read in the holidays, with the title "Books we read": a scale of twos from 0 to 14, and bars for Lan 12, Ben 7 and Kim 10; Ben's bar ends in the middle of the marks of 6 and 8.

Method: bar_graph() of the kit with a step of 2. The code checks that Ben's count is odd, so that his bar ends between two marks.
"""
from mhb.figlib import WIDE, figure
from mhb.figlib.school import kid

from s3kit import bar_graph, check

BOOKS = [12, 7, 10]


ALT = ("A bar graph titled Books we read, with bars for Lan, Ben and Kim from left to right. The scale on the left "
       "goes from 0 to 14 in twos, with a line across at each mark. Lan's bar reaches 12, Kim's reaches 10, and "
       "Ben's ends half way between the lines for 6 and 8.")


@figure("s3-bgr-books", size=(WIDE, 2.2), alt=ALT)
def books(c):
    kid(c)
    bar_graph(c, BOOKS, ["Lan", "Ben", "Kim"], 2, 14, sh=0.38, w=0.7, gap=0.55, title="Books we read")
    check("Ben between two marks", BOOKS[1] % 2, 1)
