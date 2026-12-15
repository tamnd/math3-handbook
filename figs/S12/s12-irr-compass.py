"""S12, Chapter 8, fig:irr-compass. Two numbers on the number line that no fraction names: (a) the unit square on the
segment from 0 to 1; its diagonal turns about 0 down to the line and marks sqrt(2); (b) a wheel of diameter 1 rolls
one full turn from 0, and the start point of its rim comes down at pi.

Method: in (a) the arc has the centre 0 and the radius sqrt(2), from 45 degrees down to 0 degrees, so it ends at
(sqrt(2), 0); the code checks that the corner (1, 1) is at the distance sqrt(2) from 0. In (b) the wheel has the
radius 1/2, so one turn rolls the length pi * 1 along the line.
"""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s12kit_irr import LIGHT, square  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

R2 = math.sqrt(2)
assert abs(math.hypot(1, 1) - R2) < 1e-12 and 1.41 < R2 < 1.42
RAD = 0.5
assert abs(2 * math.pi * RAD - math.pi) < 1e-12


@figure("s12-irr-compass", size=(WIDE, 1.6), panels=2, share=True, ratios=(2.9, 4.6), alt="Left: a number line with a unit square on the segment from 0 to 1, its diagonal from 0, and an arc about 0 from the far corner down to the line at root 2. Right: a wheel of diameter 1 stands at 0 with a marked point on its rim at the bottom; after one full turn, the wheel stands over pi with the marked point at the bottom again.")
def compass(a, b):
    a.number_line(0, 2, 1.0, labels=True)
    square(a, 0, 0, 1, fill=LIGHT)
    a.segment((0, 0), (1, 1), color="accent", width=1.0)
    a.arc((0, 0), R2, 0, 45, color="accent", dash="dashed", arrow="<-")
    a.point((R2, 0), r"\sqrt{2}", pos="above right", color="accent")
    a.caption = "root of two"
    b.number_line(0, 4, 1.0, labels=False)
    for k in (0, 1, 2, 4):
        b.label((k, 0), str(k), pos="below", size="footnotesize", gap=3)
    b.circle((0, RAD), RAD, color="ink", width=0.8, fill=LIGHT)
    b.circle((math.pi, RAD), RAD, color="muted", width=0.6, dash="dashed")
    b.point((0, 0), color="accent")
    b.arrow((0.2, 1.25), (math.pi - 0.2, 1.25), color="muted")
    b.label(((0.2 + math.pi - 0.2) / 2, 1.25), "one turn", pos="above", math=False, size="footnotesize")
    b.point((math.pi, 0), r"\pi", pos="below", color="accent")
    b.caption = "pi"
