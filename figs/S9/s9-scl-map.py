"""S9, Chapter 10, fig:scl-map. A map at 1 : 25,000: a village, a lake and a straight path of 6.4 cm between them.
A scale bar: 1 cm is 250 m."""

import math

from mhb.figlib import FULL, figure, tint
from s9kit_scl import scale_bar


@figure("s9-scl-map", size=(FULL, 2.8), alt="A map with a village on the left and a lake on the right, joined by a straight path marked 6.4 cm. Below, a scale bar with 0, 250 m, 500 m, 1 km and 1.5 km.")
def map_(c):
    assert 6.4 * 25000 == 160000
    c.polygon([(-0.6, -1.4), (10.6, -1.4), (10.6, 4.2), (-0.6, 4.2)], color="muted", width=0.6)
    v = (1.2, 2.6)
    for dx, dy in ((-0.5, 0.2), (-0.1, 0.45), (0.3, 0.15), (-0.35, -0.3), (0.15, -0.35), (0.55, -0.15)):
        c.polygon([(v[0] + dx - 0.13, v[1] + dy - 0.1), (v[0] + dx + 0.13, v[1] + dy - 0.1),
                   (v[0] + dx + 0.13, v[1] + dy + 0.1), (v[0] + dx - 0.13, v[1] + dy + 0.1)],
                  fill=tint("muted", 0.5), color="ink", width=0.4)
    c.text((v[0], v[1] + 0.85), "village", pos="center", size="small")
    a = math.radians(-14)
    w = (v[0] + 6.4 * math.cos(a), v[1] + 6.4 * math.sin(a))
    lake = [(w[0] + 0.3 + 1.3 * math.cos(t) + 0.15 * math.sin(3 * t), w[1] + 0.75 * math.sin(t))
            for t in [2 * math.pi * i / 72 for i in range(72)]]
    c.polygon(lake, fill=tint("accent", 0.7), color="accent", width=0.6)
    c.text((w[0] + 0.5, w[1] + 1.0), "lake", pos="center", size="small")
    c.path([v, w], color="ink", width=1.1, dash="dashed")
    c.point(v, r=2.2)
    c.point(w, r=2.2)
    m = ((v[0] + w[0]) / 2, (v[1] + w[1]) / 2)
    c.text((m[0], m[1] + 0.25), "6.4 cm", pos="above", size="small", color="accent")
    scale_bar(c, (0.2, -0.75), 1.0, ["0", "250 m", "500 m", "", "1 km", "", "1.5 km"])
    c.text((10.3, -0.65), "scale $1 : 25{,}000$", pos="left", size="small")
