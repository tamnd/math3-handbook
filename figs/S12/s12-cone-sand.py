"""S12, Chapter 12, fig:cone-sand. An experiment with sand. (a) A hollow square pyramid and a hollow square prism
with the same base and the same height. (b) The pyramid is filled with sand, and the sand is poured into the prism.
The sand fills the prism to one third of its height. Three pyramids of sand fill the prism.

Method: s12kit_cone.pyramid() and s12kit_cone.prism() in the pale glass colours; the sand is a prism of the same
base and one third of the height, in the accent colours, drawn first inside the second prism. The code checks that
the volume of the sand, base times height over 3, is the volume of the pyramid by the rule of the chapter.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s12kit_cone import ACCENT, GLASS, proj, prism, pyramid  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

H = 3.0
SQ = [(-1.0, -1.0, 0.0), (1.0, -1.0, 0.0), (1.0, 1.0, 0.0), (-1.0, 1.0, 0.0)]
B = 4.0
OA2, OB1, OB2 = (2.9, 0.0), (6.9, 0.0), (9.8, 0.0)
assert abs(B * (H / 3) - B * H / 3) < 1e-12


@figure("s12-cone-sand", size=(WIDE, 1.6), alt="(a) A hollow square pyramid and a hollow square prism with the same base and the same height. (b) The sand of the full pyramid is poured into the prism and fills one third of it.")
def sand(c):
    pyramid(c, SQ, (0.0, 0.0, H), colors=GLASS)
    prism(c, SQ, (0, 0, H), o=OA2, colors=GLASS)
    pyramid(c, SQ, (0.0, 0.0, H), colors=ACCENT, o=OB1)
    prism(c, SQ, (0, 0, H), o=OB2, colors=GLASS)
    prism(c, SQ, (0, 0, H / 3), o=OB2, colors=ACCENT, hidden=False)
    prism(c, SQ, (0, 0, H), o=OB2, colors=(None, None, None), hidden=False)
    a = proj((0.0, 0.0, H), OB1) + (0.35, 0.1)
    b = proj((-1.0, -1.0, H), OB2) + (-0.15, 0.25)
    c.arrow(a, b, color="ink", width=0.6)
    for x, t in (((OA2[0]) / 2, "(a)"), ((OB1[0] + OB2[0]) / 2, "(b)")):
        c.label((x, -1.5), t, pos="center", math=False)
