"""S3, Chapter 10, fig:bgr-bars. The fruit votes of class 3A as a bar graph with the title "Our party fruit": a scale of ones from 0 to 10, and bars for apple 6, banana 9, mango 4 and orange 7.

Method: bar_graph() of the kit. The code checks 26 votes.
"""
from mhb.figlib import WIDE, figure
from mhb.figlib.school import kid

from s3kit import bar_graph, check

VOTES = [6, 9, 4, 7]


ALT = ("A bar graph titled Our party fruit. The scale on the left goes from 0 to 10 in ones, with a line across at "
       "each number. Four bars stand on the bottom line: apple reaches 6, banana 9, mango 4 and orange 7.")


@figure("s3-bgr-bars", size=(WIDE, 2.3), alt=ALT)
def bars(c):
    kid(c)
    bar_graph(c, VOTES, ["apple", "banana", "mango", "orange"], 1, 10, sh=0.3, w=0.7, gap=0.5,
              title="Our party fruit")
    check("votes", sum(VOTES), 26)
