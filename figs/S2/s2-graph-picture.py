"""S2, Chapter 12, fig:pic-picture. The picture graph "Our favourite fruit": one row for each fruit, one picture for each child, the pictures lined up in columns.

Method: picture_graph() of the chapter helper s2graph with fruit() as the picture of each row; the title above. The code checks the counts against the tally chart.
"""
from mhb.figlib import FULL, figure
from mhb.figlib.school import kid

from s2graph import fruit, picture_graph
from s2kit import check

ROWS = (("apple", 7), ("banana", 5), ("orange", 3), ("grapes", 6))


ALT = ("A picture graph titled Our favourite fruit, with one row for each fruit and the pictures lined up in "
       "columns: apple 7 pictures, banana 5, orange 3 and grapes 6.")


@figure("s2-graph-picture", size=(FULL, 2.1), alt=ALT)
def picture(c):
    kid(c)
    check("total", sum(k for _, k in ROWS), 21)
    picture_graph(c, ROWS, lambda cc, p, half, i: fruit(cc, ROWS[i][0], p, s=0.42))
    c.text((3.5, 0.65), "Our favourite fruit", size="large")
