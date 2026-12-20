"""S7, Chapter 7, fig:cutm-para-lean. A frame of four sticks, 6 cm, 5 cm, 6 cm and 5 cm, with hinges at the corners.
(a) Upright, it is a rectangle: 6 x 5 = 30 cm². (b) Leaning so that the height is 4 cm: 6 x 4 = 24 cm². (c) Leaning
more, with a height of 3 cm: 6 x 3 = 18 cm². The sides do not change, but the area does.

Method: the slanted side goes 3 across and 4 up in (b), and 4 across and 3 up in (c), so it stays 5 cm. The asserts
check the side lengths and the areas.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_cutm import LIGHT, area, dim, dist, height, kid  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

FRAMES = [[(0, 0), (6, 0), (6, 5), (0, 5)], [(0, 0), (6, 0), (9, 4), (3, 4)], [(0, 0), (6, 0), (10, 3), (4, 3)]]
for f, h in zip(FRAMES, (5, 4, 3)):
    assert dist(f[0], f[1]) == 6 and dist(f[1], f[2]) == 5 and dist(f[3], f[0]) == 5
    assert area(f) == 6 * h


@figure("s7-cutm-para-lean", size=(FULL, 1.55), panels=3, share=True, alt="A frame with sides of 6 cm and 5 cm, three times. (a) Upright, a rectangle 6 cm by 5 cm with an area of 30 square centimetres. (b) Leaning, a parallelogram with a height of 4 cm and an area of 24 square centimetres. (c) Leaning more, with a height of 3 cm and an area of 18 square centimetres.")
def cutm_para_lean(a, b, c):
    for k, f, h, cap in ((a, FRAMES[0], 5, "30 cm²"), (b, FRAMES[1], 4, "24 cm²"), (c, FRAMES[2], 3, "18 cm²")):
        kid(k)
        k.polygon(f, fill=LIGHT, width=0.9)
        for p in f:
            k.point(p, r=1.5)
        dim(k, f[0], f[1], "6 cm", "below")
        dim(k, f[0], f[3], "5 cm", "left" if h == 5 else "above left")
        if h < 5:
            height(k, f[3], (f[3][0], 0), f[1], f"{h} cm", pos="right")
        k.caption = cap
