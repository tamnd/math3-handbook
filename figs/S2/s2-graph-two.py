"""S2, Chapter 12, fig:pic-two. How the children of class 2B come to school: walk 8, bus 12, car 6, bike 5. Each face stands for 2 children, and a half face for 1.

Method: picture_graph() of the chapter helper s2graph with per=2 and face() as the picture; the line "Each face stands for 2 children" under the graph. The code checks that the faces give back the counts.
"""
from mhb.figlib import FULL, figure
from mhb.figlib.school import kid

from s2graph import face, picture_graph
from s2kit import check

ROWS = (("walk", 8), ("bus", 12), ("car", 6), ("bike", 5))


ALT = ("A picture graph titled How we come to school, with a row of smiling faces for each way: walk 4 faces, bus 6 "
       "faces, car 3 faces, and bike 2 faces and a half face. Under the graph, a key shows one face = 2 children.")


@figure("s2-graph-two", size=(FULL, 2.4), alt=ALT)
def two(c):
    kid(c)
    for name, k in ROWS:
        check(name, 2 * (k // 2) + k % 2, k)
    y = picture_graph(c, ROWS, lambda cc, p, half, i: face(cc, p, s=0.42, half=half), per=2)
    c.text((2.9, 0.65), "How we come to school", size="large")
    face(c, (1.9, y - 0.85), s=0.42)
    c.text((2.25, y - 0.85), "= 2 children", pos="right")
