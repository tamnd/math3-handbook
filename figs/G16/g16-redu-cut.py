"""G16, Chapter 6, fig:redu-cut. The cut of the plane at the level c, with the images of the moment map below.

The circles are the levels mu = c + k/2 for k = 0, ..., 4. In the cut the point z goes to a circle with the radius
sqrt((mu - c)/pi). The program asserts by a sum over small pieces that this map keeps areas.
"""

import math

import numpy as np

from mhb.figlib import figure, style

C = 1.0
VALUES = C + 0.5 * np.arange(1, 5)
before = lambda m: math.sqrt(m / math.pi)
after = lambda m: math.sqrt(max(0.0, m - C) / math.pi)
for m, n in zip(VALUES[:-1], VALUES[1:]):
    old = math.pi * (before(n) ** 2 - before(m) ** 2)
    new = math.pi * (after(n) ** 2 - after(m) ** 2)
    assert math.isclose(old, new) and math.isclose(new, 0.5)
assert after(C) == 0

ALT = ("Two panels. On the left a shaded ring with circles around a white disc whose boundary is an orange circle. On the "
       "right the same circles, smaller, around an orange dot in a shaded disc. Below each picture there is an axis. On "
       "the left it is a half line from 0 with a mark at c, on the right the part after c is thick.")


@figure("g16-redu-cut", size=(5.0, 2.7), panels=2, alt=ALT)
def draw(a, b):
    w = np.linspace(0, 2 * math.pi, 145)
    ring = lambda r: np.stack([r * np.cos(w), r * np.sin(w)], axis=-1)
    for p, f in ((a, before), (b, after)):
        p.region(ring(f(VALUES[-1])), color="series1", k=0.82)
        for m in VALUES[:-1]:
            p.circle((0, 0), f(m), color="series1", width=style.CTRL)
        y = -1.45
        x = lambda m: -0.85 + 0.55 * m
        p.path([(x(0), y), (x(3.4), y)], color="ink", width=style.VECTOR, arrow="->")
        p.segment((x(C), y), (x(3.25), y), color="series1", width=2.0)
        p.label((x(3.4), y), r"\mu", pos="above", size="footnotesize")
        p.point((x(C), y), color="series2", r=2.2)
        p.label((x(C), y), "c", pos="below", size="footnotesize")
        p.segment((x(0), y - 0.05), (x(0), y + 0.05), color="ink", width=style.VECTOR)
        p.label((x(0), y), "0", pos="below", size="footnotesize")
        p.view(-1.2, 1.2, -1.75, 1.05)
    a.region(ring(before(C)), color="white", k=0)
    a.circle((0, 0), before(C), color="series2", width=1.5)
    b.point((0, 0), color="series2", r=2.6)
    a.caption = r"the plane without $\mu < c$"
    b.caption = "the cut"
