"""S3, Chapter 10, fig:bgr-school. How class 3B comes to school, as a bar graph on its side with the title "How we come to school": the names at the left, a scale of ones from 0 to 10 along the bottom, and bars for walk 8, bus 5, car 3 and bike 2.

Method: bar_graph() of the kit with side set. The code checks 18 children.
"""
from mhb.figlib import WIDE, figure
from mhb.figlib.school import kid

from s3kit import bar_graph, check

COUNTS = [8, 5, 3, 2]


ALT = ("A bar graph lying on its side, titled How we come to school. The ways are listed down the left: walk, bus, "
       "car and bike. The scale along the bottom goes from 0 to 10 in ones. The bars reach 8, 5, 3 and 2.")


@figure("s3-bgr-school", size=(WIDE, 1.9), alt=ALT)
def school(c):
    kid(c)
    bar_graph(c, COUNTS, ["walk", "bus", "car", "bike"], 1, 10, sh=0.4, w=0.45, gap=0.3, side=True,
              title="How we come to school")
    check("children", sum(COUNTS), 18)
