"""S2, Chapter 12, fig:pic-practice. The stickers of four children: Lan 8, Ben 11, Kim 4, Tom 9. Each star stands for 2 stickers, and a half star for 1.

Method: picture_graph() of the chapter helper s2graph with per=2 and a five-pointed star as the picture (its left half for one sticker); the line "= 2 stickers" under the graph. The code checks the counts of the solutions.
"""
import math

from mhb.figlib import FULL, figure, tint
from mhb.figlib.school import kid

from s2graph import picture_graph
from s2kit import THIN, check

ROWS = (("Lan", 8), ("Ben", 11), ("Kim", 4), ("Tom", 9))


def star(c, p, half=False, i=0, r=0.22):
    x, y = p
    pts = []
    for k in range(10):
        a = math.pi / 2 + k * math.pi / 5
        rr = r if k % 2 == 0 else 0.42 * r
        pts.append((x + rr * math.cos(a), y + rr * math.sin(a)))
    if half:
        pts = pts[:6]  # from the top point round the left side to the inner point at the bottom
    c.polygon(pts, color="ink", width=THIN, fill=tint("accent", 0.5))


ALT = ("A picture graph titled Our stickers, with a row of stars for each child: Lan 4 stars, Ben 5 stars and a "
       "half star, Kim 2 stars, and Tom 4 stars and a half star. Under the graph, a key shows one star = 2 "
       "stickers.")


@figure("s2-graph-practice", size=(FULL, 2.3), alt=ALT)
def practice(c):
    kid(c)
    check("stickers", sum(k for _, k in ROWS), 32)
    y = picture_graph(c, ROWS, star, per=2)
    c.text((3.0, 0.65), "Our stickers", size="large")
    star(c, (1.9, y - 0.85))
    c.text((2.25, y - 0.85), "= 2 stickers", pos="right")
