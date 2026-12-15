"""S7, Chapter 5, fig:perim-opening. The school garden: a rectangle 6 m long and 4 m wide with a post at each metre
of the fence. Ben adds 6 + 4 and says 10 m; Kim walks all the way around and counts 20 m of fence.

Method: the posts are the points of the border at whole metres. A closed fence with a post at each metre has as
many posts as metres, so an assert checks that there are 2 x (6 + 4) = 20 posts.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_perim import LIGHT, kid, perimeter, rect, walk  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

L, W = 6, 4
GARDEN = [(0, 0), (L, 0), (L, W), (0, W)]
POSTS = sorted({(x, y) for x in range(L + 1) for y in range(W + 1) if x in (0, L) or y in (0, W)})
assert perimeter(GARDEN) == 20 == len(POSTS)
PLANTS = [(x + 0.5, y + 0.5) for x in range(1, L - 1) for y in range(1, W - 1)]


@figure("s7-perim-opening", size=(FULL, 2.1), alt="A garden 6 metres long and 4 metres wide with a post at each metre of the fence. Arrows go all the way around. Ben says 6 plus 4 is 10 metres. Kim says she walked 20 metres.")
def opening(c):
    kid(c)
    rect(c, 0, 0, L, W, fill=LIGHT, width=1.4)
    for p in PLANTS:
        c.circle(p, 0.22, fill="white", color="accent", width=0.8)
        c.circle(p, 0.07, fill="accent", color="accent")
    for p in POSTS:
        c.circle(p, 0.09, fill="ink", color="ink")
    walk(c, GARDEN, d=0.45, trim=0.35)
    c.point((0, 0), r=2.6, color="accent")
    c.text((-0.55, -0.55), "start", pos="left", size="normalsize")
    c.label((L / 2, -0.5), "6\\text{ m}", pos="below")
    c.label((-0.5, W / 2), "4\\text{ m}", pos="left")
    c.text((L + 1.0, 3.2), "Ben: 6 + 4 = 10 m of fence?", pos="right")
    c.text((L + 1.0, 1.8), "Kim: I walked all the way", pos="right")
    c.text((L + 1.0, 1.15), "around. It is 20 m.", pos="right")
