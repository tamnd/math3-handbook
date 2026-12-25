"""G7, Chapter 4, fig:vdim-opening. The common zeros of xz and yz in space: the plane z = 0 and the line x = y = 0.

The two surfaces are V(xz), the union of the planes x = 0 and z = 0, and V(yz), the union of y = 0 and z = 0. The
program checks on a grid of integer points that their intersection is the plane together with the line.
"""

import itertools
import math

from mhb.figlib import WIDE, figure

for x, y, z in itertools.product(range(-4, 5), repeat=3):
    assert (x * z == 0 and y * z == 0) == (z == 0 or (x == 0 and y == 0))

ALT = ("A horizontal plane in space with a light grid, labelled z = 0, and a vertical line through its middle point, "
       "labelled x = y = 0. The part of the line below the plane is dashed where the plane hides it.")

S, AZ, EL = 1.5, 25, 20
HID = -S / math.cos(math.radians(AZ)) * math.tan(math.radians(EL))    # the front edge hides the line down to here


@figure("g7-vdim-opening", size=(WIDE * 0.62, 2.1), view=(AZ, EL), alt=ALT)
def opening(c):
    c.polygon3([(-S, -S, 0), (S, -S, 0), (S, S, 0), (-S, S, 0)], fill="accent", k=0.78, opacity=1.0, edge="muted")
    for i in range(1, 6):
        t = -S + i * S / 3
        c.segment((t, -S, 0), (t, S, 0), color="light", width=0.4)
        c.segment((-S, t, 0), (S, t, 0), color="light", width=0.4)
    c.segment((0, 0, 0), (0, 0, 1.2), color="ink", width=1.2)
    c.segment((0, 0, HID), (0, 0, -1.15), color="ink", width=1.2)
    c.segment((0, 0, 0), (0, 0, HID), color="ink", width=0.7, dash="dashed")
    c.point((0, 0, 0), color="ink")
    c.label((0, 0, 1.1), "x = y = 0", pos="right", gap=4)
    c.label((S, -S, 0), "z = 0", pos="below", gap=4)
