"""S18, Chapter 2, fig:rtx-side-edge (04-rtx-unit-fractions.md).

(a) A square of area 5 has the side 5^(1/2) = 2.236... (b) A cube of volume 5 has the edge 5^(1/3) = 1.709...
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s18_rtx import cube  # noqa: E402

from mhb.figlib import FULL, figure, tint  # noqa: E402

S2, S3 = 5 ** 0.5, 5 ** (1 / 3)
assert abs(S2 ** 2 - 5) < 1e-12 and abs(S3 ** 3 - 5) < 1e-12
assert round(S2, 2) == 2.24 and round(S3, 2) == 1.71


@figure("s18-rtx-side-edge", size=(FULL, 2.2), panels=2, share=True, aspect="equal", alt="Left: a square with area 5 and side 5 to the power one half, about 2.24. Right: a cube with volume 5 and edge 5 to the power one third, about 1.71.")
def side_edge(a, b):
    a.polygon([(0, 0), (S2, 0), (S2, S2), (0, S2)], fill=tint("accent", 0.85), color="ink")
    a.label((S2 / 2, S2 / 2), r"\text{area } 5", pos="center")
    a.label((S2 / 2, 0), r"5^{1/2} \approx 2.24", pos="below")
    a.caption = "a square"
    cube(b, 0, 0, S3)
    b.label((S3 / 2, S3 / 2), r"\text{volume } 5", pos="center", size="footnotesize")
    b.label((S3 / 2, 0), r"5^{1/3} \approx 1.71", pos="below")
    b.view(-0.5, 2.9, -0.5, 2.6)
    b.caption = "a cube"
