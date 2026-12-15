"""S7, Chapter 6, fig:arect-hectare. Bigger units of area. (a) A hectare is a square of 100 m by 100 m. It is cut
into 10 rows of 10 squares of 10 m by 10 m (100 m² each), so 1 ha = 10 000 m². (b) A square kilometre is a square
of 1000 m by 1000 m, cut into 10 rows of 10 hectares: 1 km² = 100 ha = 1 000 000 m².

Method: the grids have 10 rows of 10 cells; the asserts check the conversions.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_arect import LIGHT, SHADE, dim, kid, rect, squares  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

assert 100 * 100 == 10_000 and 10 * 10 * 100 == 10_000
assert 1000 * 1000 == 1_000_000 == 100 * 10_000


@figure("s7-arect-hectare", size=(FULL, 1.75), panels=2, share=True, alt="(a) A square of 100 m by 100 m, one hectare, cut into 10 rows of 10 small squares of 10 m by 10 m; one small square is shaded and marked 100 square metres. (b) A square of 1000 m by 1000 m, one square kilometre, cut into 10 rows of 10 hectares; one of them is shaded and marked 1 ha.")
def arect_hectare(a, b):
    kid(a)
    kid(b)
    squares(a, 0, 0, 10, 10, fill=LIGHT)
    a.polygon(rect(0, 0, 1, 1), fill=SHADE, width=0.6)
    dim(a, (0, 10), (10, 10), "100 m", "above")
    dim(a, (10, 0), (10, 10), "100 m", "right")
    dim(a, (0, 0), (1, 0), "10 m", "below")
    a.arrow((-2.6, 2.6), (0.5, 0.6), width=0.5)
    a.text((-2.6, 2.6), "100 m²", pos="above")
    a.caption = "1 hectare = 10 000 m²"
    squares(b, 0, 0, 10, 10, fill=LIGHT)
    b.polygon(rect(0, 0, 1, 1), fill=SHADE, width=0.6)
    dim(b, (0, 10), (10, 10), "1 km = 1000 m", "above")
    dim(b, (10, 0), (10, 10), "1 km", "right")
    dim(b, (0, 0), (1, 0), "100 m", "below")
    b.arrow((-2.6, 2.6), (0.5, 0.6), width=0.5)
    b.text((-2.6, 2.6), "1 ha", pos="above")
    b.caption = "1 km² = 100 hectares"
