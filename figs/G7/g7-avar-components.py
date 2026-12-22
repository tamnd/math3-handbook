"""G7, Chapter 1, fig:avar-components. The variety V(xz, yz) in space: the plane z = 0 and the z-axis.

The program checks on a grid of integer points that xz = yz = 0 holds exactly on the union of the two components.
"""

import itertools
import math

from mhb.figlib import WIDE, figure

for x, y, z in itertools.product(range(-3, 4), repeat=3):
    assert (x * z == 0 and y * z == 0) == (z == 0 or (x == 0 and y == 0))

ALT = ("A shaded horizontal plane in space, labelled V(z), and a vertical line, labelled V(x, y), that passes through it "
       "in one point, the origin. The part of the line that the plane hides is dashed.")

S = 1.3
HID = -S / math.cos(math.radians(30)) * math.tan(math.radians(18))    # the front edge hides the axis down to this z


@figure("g7-avar-components", size=(WIDE * 0.72, 2.2), view=(-60, 18), alt=ALT)
def components(c):
    c.polygon3([(-S, -S, 0), (S, -S, 0), (S, S, 0), (-S, S, 0)], fill="accent", k=0.72, opacity=1.0, edge="muted")
    c.segment((0, 0, 0), (0, 0, 1.25), color="ink", width=1.2)
    c.segment((0, 0, HID), (0, 0, -1.0), color="ink", width=1.2)
    c.segment((0, 0, 0), (0, 0, HID), color="ink", width=0.7, dash="dashed")
    c.point((0, 0, 0), color="ink")
    c.label((0, 0, 1.25), "V(x, y)", pos="right", size="footnotesize")
    c.label((0.75, 0.35, 0), "V(z)", pos="center", size="footnotesize")
