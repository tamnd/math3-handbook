"""S12, Chapter 6, fig:simf-grid. Enlargements from the origin on the grid. (a) The scale factor 2 takes the
triangle (1, 1), (3, 1), (1, 2) to (2, 2), (6, 2), (2, 4). (b) The scale factor 1/2 takes the rectangle (2, 2),
(6, 2), (6, 4), (2, 4) to (1, 1), (3, 1), (3, 2), (1, 2).

Method: the rule (x, y) -> (kx, ky). The code checks the image corners against the text.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s12kit_simf import IMAGE, LINE, START, P, enlarge  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

O = P(0, 0)
TRI = [P(1, 1), P(3, 1), P(1, 2)]
TRI2 = [enlarge(p, O, 2) for p in TRI]
assert [tuple(p) for p in TRI2] == [(2, 2), (6, 2), (2, 4)]
RECT = [P(2, 2), P(6, 2), P(6, 4), P(2, 4)]
RECT2 = [enlarge(p, O, 0.5) for p in RECT]
assert [tuple(p) for p in RECT2] == [(1, 1), (3, 1), (3, 2), (1, 2)]


@figure("s12-simf-grid", size=(WIDE, 2.0), panels=2, alt="Two coordinate grids. In the first a small triangle with corners 1 1, 3 1 and 1 2 and its image with the scale factor 2 from the origin, with corners 2 2, 6 2 and 2 4. In the second a rectangle with corners 2 2, 6 2, 6 4 and 2 4 and its image with the scale factor one half, with corners 1 1, 3 1, 3 2 and 1 2.")
def simf_grid(a, b):
    for c, start, img, cap in ((a, TRI, TRI2, "scale factor 2"), (b, RECT, RECT2, "scale factor 1/2")):
        c.axes(0, 6.6, 0, 4.6, xticks=range(1, 7), yticks=range(1, 5), grid=True)
        for p in TRI2 if c is a else RECT:
            c.segment(O, p, color="muted", dash="dashed", width=0.5)
        c.polygon(start, fill=START, color="ink", width=LINE)
        c.polygon(img, fill=IMAGE, color="accent", width=LINE)
        c.caption = cap
