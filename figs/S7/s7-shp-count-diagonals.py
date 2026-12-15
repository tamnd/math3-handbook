"""S7, Chapter 3, fig:shp-count-diagonals. All the diagonals of three polygons (Section 5): a quadrilateral has 2, a
pentagon 5 and a hexagon 9. From one corner a polygon with n corners has n - 3 diagonals, because the corner itself
and its two neighbours are left out.

Method: the diagonals are all pairs of corners that are not next to each other; asserts check the counts 2, 5 and 9
and the rule n (n - 3) / 2.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_shp import LIGHT, LINE, frame, kid, regular  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402


def diagonals(n):
    return [(i, j) for i in range(n) for j in range(i + 2, n) if not (i == 0 and j == n - 1)]


COUNTS = {n: len(diagonals(n)) for n in (4, 5, 6)}
assert COUNTS == {4: 2, 5: 5, 6: 9} and all(COUNTS[n] == n * (n - 3) // 2 for n in COUNTS)


@figure("s7-shp-count-diagonals", size=(FULL * 0.75, 1.3), panels=3, share=True, alt="Three shapes with all their diagonals dashed: a quadrilateral with 2 diagonals, a pentagon with 5 and a hexagon with 9.")
def shp_count_diagonals(*ks):
    for k, n in zip(ks, (4, 5, 6)):
        kid(k, "normalsize")
        frame(k, -0.95, -0.95, 0.95, 0.95)
        pts = regular((0.0, 0.0), 0.9, n, start=90 if n != 4 else 45)
        k.polygon(pts, fill=LIGHT, color="ink", width=LINE)
        for i, j in diagonals(n):
            k.segment(pts[i], pts[j], color="accent", width=0.7, dash="dashed")
        for p in pts:
            k.point(p, r=1.5)
        k.caption = f"{COUNTS[n]} diagonals"
