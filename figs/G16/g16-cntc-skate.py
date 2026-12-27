"""G16, Chapter 8, fig:cntc-skate. A move of a skate to the side with four arcs.

(a) The path in the plane. (b) The angle of the blade as a function of the length of the way. The program asserts that
the velocity is always in the direction of the blade, and that the move ends at (0, 4(1 - cos t)) with the angle 0.
"""

import math

import numpy as np

from mhb.figlib import figure, style

T = 0.95
s = np.array([0.0, 0.0, 0.0])
arcs = []
for v, w in ((1, 1), (1, -1), (-1, -1), (-1, 1)):
    u = np.linspace(0, T, 41)
    th = s[2] + w * u
    x = s[0] + v / w * (np.sin(th) - math.sin(s[2]))
    y = s[1] - v / w * (np.cos(th) - math.cos(s[2]))
    dx, dy = np.gradient(x, u, edge_order=2), np.gradient(y, u, edge_order=2)
    assert np.allclose(np.sin(th) * dx - np.cos(th) * dy, 0, atol=1e-3)
    assert np.all(v * (np.cos(th) * dx + np.sin(th) * dy) > 0.99)
    arcs.append(np.stack([x, y, th], axis=-1))
    s = arcs[-1][-1]
assert np.allclose(s, (0, 4 * (1 - math.cos(T)), 0), atol=1e-12)

ALT = ("Two panels. On the left a path that starts at a dot at the bottom, swings to the right and up in two solid "
       "blue arcs to a turning point, and comes back to the left in two dashed orange arcs. It ends straight above "
       "the start. Short bars along the path show the blade. On the right the angle theta rises, falls through zero, "
       "and rises to zero again.")


@figure("g16-cntc-skate", size=(5.0, 2.25), panels=2, share=False, ratios=(1, 1.15), alt=ALT)
def draw(a, b):
    for k, p in enumerate(arcs):
        col = ("series1", "series2")[k // 2]
        a.path(p[:, :2], color=col, width=1.2, dash=("solid", "dashed")[k // 2])
        for i in (10, 30):
            m, e = p[i, :2], 0.11 * np.array([math.cos(p[i, 2]), math.sin(p[i, 2])])
            a.segment(m - e, m + e, color="ink", width=2.2)
    end = arcs[3][-1, :2]
    a.point((0, 0), color="ink", r=2.2)
    a.point(end, color="ink", r=2.2, hollow=True)
    a.text((0, 0), "start", pos="below")
    a.text(end, "end", pos="above")
    a.view(-0.3, 1.8, -0.2, 1.9)
    a.caption = "the path"
    f = 0.62
    b.path([(-0.1, 0), (f * 4 * T + 0.25, 0)], color="muted", width=style.AXIS, arrow="->")
    b.path([(0, -0.85), (0, 0.95)], color="muted", width=style.AXIS, arrow="->")
    b.label((0, 0.95), r"\theta", pos="right")
    for k, p in enumerate(arcs):
        q = [(f * k * T, f * p[0, 2]), (f * (k + 1) * T, f * p[-1, 2])]
        b.path(q, color=("series1", "series2")[k // 2], width=1.2, dash=("solid", "dashed")[k // 2])
    b.text((f * T, f * T), "forward", pos="above right", color="series1")
    b.text((f * 3 * T, -f * T), "backward", pos="below", color="series2")
    b.view(-0.15, 2.75, -0.95, 1.05)
    b.caption = r"the angle $\theta$"
