"""S7, Chapter 1, fig:pla-count-segments. Points on a circle, no three on one line, and every line segment that
joins two of them: 2 points give 1 segment, 3 give 3, 4 give 6 and 5 give 10.

Method: the program draws one segment for each pair of points and counts them; an assert checks the count against
n x (n - 1) / 2, the rule of prop:pla-count-segments.
"""

import itertools
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_pla import dot, kid, polar  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402


def joined(c, n):
    pts = [polar((0, 0), 1.0, 90 + 360 * k / n) for k in range(n)] if n > 2 else [(-0.9, 0.0), (0.9, 0.0)]
    count = 0
    for p, q in itertools.combinations(pts, 2):
        c.segment(p, q, color="accent", width=1.0)
        count += 1
    for p in pts:
        dot(c, p)
    c.segment((-1.05, -1.05), (-1.05, -1.05), color="white", width=0.1)    # the same frame for each panel
    c.segment((1.05, 1.05), (1.05, 1.05), color="white", width=0.1)
    assert count == n * (n - 1) // 2
    c.caption = f"{n} points: {count} segment" + ("" if count == 1 else "s")
    return count


@figure("s7-pla-count-segments", size=(FULL, 1.55), panels=4, share=True, alt="Points joined by line segments. 2 points give 1 segment, 3 points give 3 segments, 4 points give 6 segments and 5 points give 10 segments.")
def pla_count_segments(a, b, c, d):
    for k, n in zip((a, b, c, d), (2, 3, 4, 5)):
        kid(k, "normalsize")
        joined(k, n)
