"""G16, Chapter 10, fig:nsqz-packing. Four triangles in a triangle, and the fractions for k = 1, ..., 9 equal balls.

The program asserts that the four triangles have the size of a ball with r^2 = 1/2 and fill the large one, that the
fractions are k r^4 for the listed r^2, and that they respect the volume bound and the bound k/4.
"""

import math

import numpy as np

from mhb.figlib import figure

area = lambda t: abs(np.linalg.det(np.array([np.subtract(t[1], t[0]), np.subtract(t[2], t[0])]))) / 2
CORNER = [[(0, 0), (0.5, 0), (0, 0.5)], [(0.5, 0), (1, 0), (0.5, 0.5)], [(0, 0.5), (0.5, 0.5), (0, 1)],
          [(0.5, 0.5), (0, 0.5), (0.5, 0)]]
assert all(math.isclose(area(t), 0.5**2 / 2) for t in CORNER) and math.isclose(sum(map(area, CORNER)), 0.5)
R2 = [1, 1 / 2, 1 / 2, 1 / 2, 2 / 5, 2 / 5, 3 / 8, 6 / 17, 1 / 3]
FILL = [k * r * r for k, r in enumerate(R2, 1)]
assert np.allclose(FILL, [1, 1 / 2, 3 / 4, 1, 4 / 5, 24 / 25, 63 / 64, 288 / 289, 1])
assert all(v <= 1 + 1e-12 and (k == 1 or v <= k / 4 + 1e-12) for k, v in enumerate(FILL, 1))

ALT = ("Two panels. On the left a right triangle divided into four equal triangles of two colors, three blue ones at the "
       "corners and an orange one in the middle. On the right nine blue columns, numbered 1 to 9. The second has half "
       "of the full height, the third three quarters and the fifth four fifths. The others have nearly the full height or "
       "reach it. A dashed line marks the full height. Short orange lines lie on top of the columns 2, 3 and 4.")


@figure("g16-nsqz-packing", size=(5.2, 2.3), panels=2, share=False, ratios=(1, 1.6), alt=ALT)
def draw(a, b):
    for t, col in zip(CORNER, ("series1",) * 3 + ("series2",)):
        a.region(t, color=col, k=0.8, edge=col, width=0.8)
    a.axes(0, 1, 0, 1, xlabel="x_1", ylabel="x_2", xticks=(1,), yticks=(1,), zero="0", over=0.12)
    a.view(-0.18, 1.3, -0.2, 1.3)
    b.aspect = "auto"
    for k, v in enumerate(FILL, 1):
        b.region([(k - 0.3, 0), (k + 0.3, 0), (k + 0.3, v), (k - 0.3, v)], color="series1", k=0.7, edge="series1",
                 width=0.7)
        b.label((k, 0), str(k), pos="below", size="footnotesize")
        if 2 <= k <= 4:
            b.path([(k - 0.42, k / 4), (k + 0.42, k / 4)], color="series2", width=1.8)
    b.path([(0.4, 0), (9.7, 0)], color="ink", width=0.5)
    b.path([(0.4, 1), (9.7, 1)], color="muted", width=0.8, dash="dashed")
    b.label((0.35, 1), "1", pos="left", size="footnotesize")
    b.label((0.35, 0), "0", pos="left", size="footnotesize")
    b.view(-0.2, 9.9, -0.17, 1.12)
