"""S3, Chapter 10, fig:bgr-game. Roll and graph after 20 rolls, with the title "20 rolls of a die": a bar graph on squared paper with a scale of ones from 0 to 6, and bars for the numbers 1 to 6 of heights 3, 4, 2, 5, 3 and 3.

Method: bar_graph() of the kit with squares set, as a graph on squared paper. The code checks 20 rolls.
"""
from mhb.figlib import WIDE, figure
from mhb.figlib.school import kid

from s3kit import bar_graph, check

ROLLS = [3, 4, 2, 5, 3, 3]


@figure("s3-bgr-game", size=(WIDE, 2.0))
def game(c):
    kid(c)
    bar_graph(c, ROLLS, [str(k) for k in range(1, 7)], 1, 6, sh=0.32, squares=True, title="20 rolls of a die")
    check("rolls", sum(ROLLS), 20)
