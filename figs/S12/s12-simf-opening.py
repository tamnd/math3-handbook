"""S12, Chapter 6, fig:simf-opening. Mai on the near bank of a river and a tree T on the far bank. She puts stick
A opposite the tree, walks along the bank to stick B and on to stick C, and then walks away from the river to
stick D, where B hides the tree. The width AT is the question of the chapter.

Method: the river is 15 m wide, AB = 12 m, BC = 4 m and CD = 5 m, so the line from T through B reaches D. The code
checks that T, B and D are on one line and that AT is at a right angle to the bank.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s12kit_simf import P, area  # noqa: E402

from mhb.figlib import figure, tint  # noqa: E402

T, A, B, C, D = P(0, 15), P(0, 0), P(12, 0), P(16, 0), P(16, -5)
assert abs(area([T, B, D])) < 1e-9
assert abs((T - A) @ (B - A)) < 1e-9

WATER = tint("accent", 0.9)


@figure("s12-simf-opening", size=(3.3, 3.0), alt="A river seen from above, 15 metres wide. A tree stands on the far bank. On the near bank there are three sticks A, B and C along the bank, and a fourth stick D away from the river behind C. A dashed sight line goes from D through B to the tree. The width from A to the tree is marked with a question mark.")
def simf_opening(a):
    a.region([P(-3, 0), P(19, 0), P(19, 15), P(-3, 15)], color="accent", k=0.9)
    a.segment(P(-3, 0), P(19, 0), color="ink")
    a.segment(P(-3, 15), P(19, 15), color="ink")
    a.segment(T, T + P(0, 1.2), color="ink", width=1.4)
    a.circle(T + P(0, 2.1), 1.0, fill=tint("accent", 0.5), color="ink", width=0.6)
    a.point(T, "T", pos="below left")
    a.segment(A, T, color="muted", dash="dashed")
    a.label(P(0, 7.5), "?", pos="left", math=False)
    a.path([T, B, D], color="accent", dash="dashed")
    a.segment(C, D, color="ink")
    a.right_angle(A, B, T)
    a.right_angle(C, D, A)
    for p, s, pos in ((A, "A", "below left"), (B, "B", "below left"), (C, "C", "above right"), (D, "D", "below")):
        a.point(p, s, pos=pos)
    a.text(P(8, 7.5), "river", color="muted")
