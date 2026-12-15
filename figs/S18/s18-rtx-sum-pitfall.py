"""S18, Chapter 2, fig:rtx-sum-pitfall (03-rtx-root-rules.md).

(a) Cubes with the edges 2 and 3 (volumes 8 and 27). (b) One cube with the volume 35 has the edge
35^(1/3) = 3.271..., far less than 2 + 3 = 5; a dashed square of side 5 shows the wrong edge.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s18_rtx import cube  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

E = 35 ** (1 / 3)
assert 2 ** 3 + 3 ** 3 == 35 and abs(E ** 3 - 35) < 1e-9 and 3.27 < E < 3.28 and E < 5


@figure("s18-rtx-sum-pitfall", size=(FULL, 2.5), panels=2, share=True, aspect="equal", alt="Left: two cubes with edges 2 and 3 and volumes 8 and 27. Right: one cube with volume 35 and edge about 3.27, drawn inside a dashed square of side 5, which shows that the edge is much less than 5.")
def sum_pitfall(a, b):
    cube(a, 0, 0, 2)
    a.label((1, 1), "8", pos="center")
    a.label((1, 0), "2", pos="below")
    cube(a, 3.2, 0, 3)
    a.label((4.7, 1.5), "27", pos="center")
    a.label((4.7, 0), "3", pos="below")
    a.caption = "volumes 8 and 27"
    b.polygon([(0, 0), (5, 0), (5, 5), (0, 5)], color="muted", dash="dashed")
    cube(b, 0, 0, E)
    b.label((E / 2, E / 2), "35", pos="center")
    b.label((E / 2, 0), r"\sqrt[3]{35} \approx 3.27", pos="below")
    b.brace((5.15, 5), (5.15, 0), "5", color="muted")
    b.caption = "volume 35"
