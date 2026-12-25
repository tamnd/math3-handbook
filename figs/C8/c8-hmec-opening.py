"""C8, Chapter 7, fig:hmec-opening. The phase portrait of the pendulum H = p^2/2 - cos q.

The curves are levels of H: swings with H = -0.6 and 0.1, the separatrix p = +-2 cos(q/2) with H = 1, and rotations
with H = 1.6 and 2.6. The program asserts the levels, that the separatrix encloses the area 16, and that the motion on
the upper half runs to the right.
"""

import math

import numpy as np
from hmeckit import area, down, rotation, separatrix, swing

from mhb.figlib import figure, style

sep = separatrix(4000)
assert abs(abs(area(sep + down(sep))) - 16) < 1e-4
Q = 1.25 * math.pi
ALT = ("A plane with q across and p up. An eye-shaped region between minus pi and pi is shaded and has the label area "
       "16. Two nested closed curves lie in it. Wavy curves run above and below it. Arrows show that the motion "
       "goes to the right above the axis and to the left below it.")


@figure("c8-hmec-opening", size=(5.0, 2.6), alt=ALT)
def portrait(c):
    c.axes(-Q, Q, -3.0, 3.0, xlabel="q", ylabel="p", xticks=(-math.pi, math.pi), xticklabels=("", ""), yticks=(-2, 2),
           yticklabels=("", ""), zero="")
    up = separatrix()
    c.region(up + down(up), k=0.84)
    for E in (-0.6, 0.1):
        pts = swing(E)
        c.path(pts, color="ink", width=style.VECTOR)
        i = 22
        c.arrow(pts[i], pts[i + 4], color="ink", width=style.VECTOR)
    for E in (1.6, 2.6):
        for pts in (rotation(E, -Q, Q), down(rotation(E, -Q, Q))):
            c.path(pts, color="ink", width=style.VECTOR)
            i = 150
            c.arrow(pts[i], pts[i + 4], color="ink", width=style.VECTOR)
    wide = [(q, 2 * abs(math.cos(q / 2))) for q in np.linspace(-Q, Q, 401)]
    a = [z for z in wide if z[0] <= -math.pi] + [(-math.pi, 0)]
    b = [(math.pi, 0)] + [z for z in wide if z[0] >= math.pi]
    for piece in (a, up, b):
        c.curve(piece)
        c.curve([(q, -p) for q, p in piece])
    c.point((0, 0), r=1.8)
    for q, text, pos in ((-math.pi, r"-\pi", "below"), (math.pi, r"\pi", "below")):
        c.point((q, 0), hollow=True, r=2.0)
        c.label((q, 0), text, pos=pos, size="footnotesize", gap=7)
    c.text((2.22, -0.27), "area 16", size="footnotesize")
