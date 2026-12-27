"""N24, Chapter 5, fig:layr-angle. One arc of the unit circle, seen from inside, from the circle and from outside.

The arc goes from -50 to 50 degrees. The points are (0, 0), (-1, 0) and (-2.5, 0). The program computes the integral of
the kernel along the arc and compares it with the angle over 2 pi. For the whole circle it gets -1, -1/2 and 0.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

H = math.radians(50)
END = (math.cos(H), math.sin(H))
SEEN = {}
for _p in (0.0, -1.0, -2.5):
    SEEN[_p] = 2 * math.degrees(math.atan2(END[1], END[0] - _p))

    def _k(t, p=_p):
        return ((p - np.cos(t)) * np.cos(t) - np.sin(t) ** 2) / (2 * np.pi * ((p - np.cos(t)) ** 2 + np.sin(t) ** 2))
    _m = (np.arange(4000) + 0.5) / 4000
    assert abs(_k(-H + 2 * H * _m).mean() * 2 * H + math.radians(SEEN[_p]) / (2 * math.pi)) < 1e-6
    assert abs(_k(2 * np.pi * _m).mean() * 2 * np.pi - {0.0: -1, -1.0: -0.5, -2.5: 0}[_p]) < 1e-6
assert abs(SEEN[0.0] - 100) < 1e-9 and abs(SEEN[-1.0] - 50) < 1e-9 and abs(SEEN[-2.5] - 27.4) < 0.05

ALT = ("Three pictures of the same circle with a thick arc on its right side. Two segments go from a point x to the ends "
       "of the arc. In the first picture x is the center, and the angle at x is 100 degrees. In the second one x is the "
       "point of the circle on the left, and the angle is 50 degrees. In the third one x is outside on the left, and the "
       "angle is 27.4 degrees.")


@figure("n24-layr-angle", size=(FULL * 0.98, 2.0), panels=3, ratios=(1, 1, 1.75), alt=ALT)
def angle(*panels):
    arc = [(math.cos(t), math.sin(t)) for t in np.linspace(-H, H, 41)]
    for c, (p, deg), r in zip(panels, SEEN.items(), (9, 14, 24)):
        c.circle((0, 0), 1.0, color="muted", width=0.7)
        c.curve(arc, color="accent", width=2.0)
        for s in (1, -1):
            c.segment((p, 0), (END[0], s * END[1]), color="ink", width=0.7)
        c.angle((p, 0), (END[0], -END[1]), END, r=r)
        c.point((p, 0), "x", pos="left", r=1.8)
        text = f"{deg:.0f}" if abs(deg - round(deg)) < 1e-6 else f"{deg:.1f}"
        c.label((p + {0.0: 0.23, -1.0: 0.4, -2.5: 0.72}[p], 0), text + r"^\circ", pos="right", size="scriptsize", gap=1)
