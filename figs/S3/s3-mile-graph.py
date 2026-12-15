"""S3, milestone check, fig:s3-mile-graph. A bar graph with the title "Our sports": a scale of fives from 0 to 35, and bars for football 30, swimming 15, running 20 and tennis 10.

Method: bar_graph() of the kit with a step of 5. The code checks 75 children in all.
"""
from mhb.figlib import WIDE, figure
from mhb.figlib.school import kid

from s3kit import bar_graph, check

SPORTS = [30, 15, 20, 10]


@figure("s3-mile-graph", size=(WIDE, 2.2))
def graph(c):
    kid(c)
    bar_graph(c, SPORTS, ["football", "swimming", "running", "tennis"], 5, 35, sh=0.3, w=0.7, gap=0.5,
              title="Our sports")
    check("children", sum(SPORTS), 75)
