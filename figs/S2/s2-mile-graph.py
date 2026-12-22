"""S2, milestone check, fig:s2-mile-graph. The apples that a class picks: Monday 6, Tuesday 9, Wednesday 4. Each apple stands for 2 apples, and a half apple for 1.

Method: picture_graph() of the Chapter 12 helper s2graph with per=2 and fruit() as the picture; a half apple is the left half of the disc. The line "= 2 apples" under the graph. The code checks the total 19 of the answers.
"""
import numpy as np

from mhb.figlib import FULL, figure, tint
from mhb.figlib.school import kid

from s2graph import fruit, picture_graph
from s2kit import THIN, check

ROWS = (("Monday", 6), ("Tuesday", 9), ("Wednesday", 4))


def apple(c, p, half=False, i=0, s=0.42):
    if not half:
        fruit(c, "apple", p, s=s)
        return
    x, y = p
    r = 0.45 * s
    t = np.linspace(np.pi / 2, 3 * np.pi / 2, 25)
    pts = [(x + r * np.cos(a), y - 0.05 * s + r * np.sin(a)) for a in t]
    c.polygon(pts, color="ink", width=THIN, fill=tint("accent", 0.5))


ALT = ("A picture graph titled Apples we picked, with a row of apples for each day: Monday 3 apples, Tuesday 4 "
       "apples and a half apple, Wednesday 2 apples. Under the graph, a key shows one apple = 2 apples.")


@figure("s2-mile-graph", size=(FULL, 2.0), alt=ALT)
def graph(c):
    kid(c)
    check("apples", sum(k for _, k in ROWS), 19)
    y = picture_graph(c, ROWS, apple, per=2, name_w=1.9)
    c.text((3.0, 0.65), "Apples we picked", size="large")
    apple(c, (2.2, y - 0.85))
    c.text((2.55, y - 0.85), "= 2 apples", pos="right")
