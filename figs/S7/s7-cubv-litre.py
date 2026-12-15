"""S7, Chapter 10, fig:cubv-litre. One litre is 1000 cubic centimetres. (a) One layer of a cube with edges of 10 cm
holds 10 x 10 = 100 cubes of 1 cm. (b) Ten layers fill the cube: 10 x 100 = 1000 cubic centimetres, which is
1 litre. The cube of 1 cm in the front corner is 1 millilitre.

Method: s7_cubv.box with the unit squares on its faces: 10 by 10 by 1 and 10 by 10 by 10; the small cube in the
corner of (b) is drawn darker. The asserts check 10 x 10 = 100 and 10 x 100 = 1000.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_cubv import ACCENT, P, box, dim, dims, faces, kid, TOP  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

N = 10
LAYER = N * N
LITRE = N * LAYER
assert LAYER == 100 and LITRE == 1000


@figure("s7-cubv-litre", size=(FULL * 0.85, 1.75), panels=2, share=True, alt="(a) A flat layer 10 cm by 10 cm and 1 cm high, made of 100 small cubes. (b) A cube with edges of 10 cm, made of 10 such layers: 1000 small cubes. One small cube in the front corner is shaded darker.")
def cubv_litre(a, b):
    kid(a)
    kid(b)
    box(a, N, N, 1, grid=True, width=0.7)
    dim(a, P(0, 0, 0), P(N, 0, 0), "10 cm", "below")
    dim(a, P(N, 0, 0), P(N, N, 0), "10 cm", "below right")
    a.caption = "one layer: 100 cm$^3$"
    box(b, N, N, N, grid=True, width=0.7)
    fr, tp, sd = faces(0, 0, 0, 1, 1, 1)
    for f in (fr, tp, sd):
        b.polygon(f, fill=TOP, width=0.5)
    dims(b, N, N, N, "10 cm", "10 cm", "10 cm")
    b.caption = "ten layers: 1000 cm$^3$ = 1 L"
