"""S7, Chapter 5, fig:perim-posts. Fence posts every 2 m. (a) Around a garden 10 m by 6 m: the fence is 32 m long,
and there are 32 / 2 = 16 posts and 16 gaps. (b) Along a straight fence of 10 m: 5 gaps, but 6 posts, because the
fence does not close.

Method: the posts are the points of the border at every 2 m; asserts count them and the gaps.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_perim import LIGHT, kid, perimeter, rect  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

L, W, STEP = 10, 6, 2
RING = [(x, y) for x in range(0, L + 1, STEP) for y in range(0, W + 1, STEP) if x in (0, L) or y in (0, W)]
LINE = [(x, 0) for x in range(0, L + 1, STEP)]
assert perimeter([(0, 0), (L, 0), (L, W), (0, W)]) == 32 and len(RING) == 32 // STEP == 16
assert len(LINE) == L // STEP + 1 == 6


@figure("s7-perim-posts", size=(FULL, 1.5), panels=2, ratios=(1.25, 1), share=True, alt="A garden 10 metres by 6 metres with a fence post every 2 metres: 16 posts. A straight fence 10 metres long with a post every 2 metres: 6 posts.")
def posts(a, b):
    for c in (a, b):
        kid(c, "normalsize")
    rect(a, 0, 0, L, W, fill=LIGHT, width=1.0)
    for p in RING:
        a.circle(p, 0.22, fill="ink", color="ink")
    a.label((L / 2, 0), "10\\text{ m}", pos="below", gap=6)
    a.label((0, W / 2), "6\\text{ m}", pos="left", gap=6)
    a.caption = "around the garden: 16 posts"
    b.segment((0, 0), (L, 0), color="ink", width=1.6)
    b.segment((0, 0.5), (L, 0.5), color="ink", width=1.0)
    for p in LINE:
        b.circle(p, 0.22, fill="ink", color="ink")
        b.segment(p, (p[0], 0.7), color="ink", width=1.6)
    for x in range(0, L, STEP):
        b.label((x + STEP / 2, 0), "2\\text{ m}", pos="below", gap=6, size="small")
    b.view(-0.6, L + 0.6, -1.0, W)
    b.caption = "a straight fence: 6 posts"
