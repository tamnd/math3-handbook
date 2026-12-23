"""S2, Chapter 12, fig:pic-books. The books that Ben's class reads in a week: Monday 4, Tuesday 6, Wednesday 3, Thursday 7, Friday 5. Each book picture stands for 1 book.

Method: picture_graph() of the chapter helper s2graph with a small closed book (a rectangle with a spine) as the picture; the title above. The code checks the total 25.
"""
from mhb.figlib import FULL, figure, tint
from mhb.figlib.school import kid

from s2graph import picture_graph
from s2kit import THIN, check

ROWS = (("Monday", 4), ("Tuesday", 6), ("Wednesday", 3), ("Thursday", 7), ("Friday", 5))


def book(c, p, half, i):
    x, y = p
    c.polygon([(x - 0.15, y - 0.2), (x + 0.15, y - 0.2), (x + 0.15, y + 0.2), (x - 0.15, y + 0.2)], color="ink",
              width=THIN, fill=tint("accent", 0.6))
    c.segment((x - 0.09, y - 0.2), (x - 0.09, y + 0.2), color="ink", width=0.3)


ALT = ("A picture graph titled Books we read this week, with one row for each day and a small book picture for each "
       "book: Monday 4 books, Tuesday 6, Wednesday 3, Thursday 7 and Friday 5.")


@figure("s2-graph-books", size=(FULL, 2.6), alt=ALT)
def books(c):
    kid(c)
    check("total", sum(k for _, k in ROWS), 25)
    picture_graph(c, ROWS, book, name_w=2.0)
    c.text((3.6, 0.65), "Books we read this week", size="large")
