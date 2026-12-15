"""S7, Chapter 10, fig:cubv-million. Why 1 cubic metre is 1 000 000 cubic centimetres. (a) A row of 100 cubes of
1 cm makes a rod 1 m long: 100 cubic centimetres. (b) 100 rods side by side make a layer 1 m by 1 m and 1 cm thick:
10 000 cubic centimetres. (c) 100 layers make the cube of 1 m: 1 000 000 cubic centimetres. The lines are 10 cm
apart, and the thickness of 1 cm is drawn bigger so that it shows.

Method: all three pictures are boxes in metres: 1 by 0.01 by 0.01, 1 by 1 by 0.01 and 1 by 1 by 1, with the 1 cm
thickness drawn as T = 0.06. The asserts check the counts 100, 100 x 100 and 100 x 100 x 100.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_cubv import ACCENT, P, THIN, dim, faces, kid  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

T = 0.06
ROW = 100
LAYER = 100 * ROW
CUBE = 100 * LAYER
assert (ROW, LAYER, CUBE) == (100, 10_000, 1_000_000)
STEPS = [k / 10 for k in range(1, 10)]


def solid(c, l, w, h):
    fr, tp, sd = faces(0, 0, 0, l, w, h)
    c.polygon(fr, fill=ACCENT[0], width=0.8)
    c.polygon(tp, fill=ACCENT[1], width=0.8)
    c.polygon(sd, fill=ACCENT[2], width=0.8)
    for s in STEPS:
        c.segment(P(s, 0, 0), P(s, 0, h), width=THIN)
        c.segment(P(s, 0, h), P(s, w, h), width=THIN)
        if w > T:
            c.segment(P(0, s, h), P(l, s, h), width=THIN)
            c.segment(P(l, s, 0), P(l, s, h), width=THIN)
        if h > T:
            c.segment(P(0, 0, s), P(l, 0, s), width=THIN)
            c.segment(P(l, 0, s), P(l, w, s), width=THIN)


@figure("s7-cubv-million", size=(FULL, 1.55), panels=3, share=True, alt="(a) A rod 1 m long made of a row of 100 small cubes of 1 cm. (b) A flat layer 1 m by 1 m and 1 cm thick, made of 100 rods. (c) A cube of 1 m made of 100 layers.")
def cubv_million(a, b, c):
    for p in (a, b, c):
        kid(p)
    solid(a, 1, T, T)
    dim(a, P(0, 0, 0), P(1, 0, 0), "1 m", "below")
    a.text(P(0.5, 0, 0.35), "100 cm$^3$", size="normalsize")
    a.caption = "a row of 100 cubes"
    solid(b, 1, 1, T)
    dim(b, P(0, 0, 0), P(1, 0, 0), "1 m", "below")
    dim(b, P(1, 0, 0), P(1, 1, 0), "1 m", "below right")
    b.text(P(0.5, 0.5, 0.45), "10 000 cm$^3$", size="normalsize")
    b.caption = "a layer of 100 rows"
    solid(c, 1, 1, 1)
    dim(c, P(0, 0, 0), P(1, 0, 0), "1 m", "below")
    dim(c, P(0, 0, 0), P(0, 0, 1), "1 m", "left")
    dim(c, P(1, 0, 0), P(1, 1, 0), "1 m", "below right")
    c.caption = "100 layers: 1 000 000 cm$^3$"
