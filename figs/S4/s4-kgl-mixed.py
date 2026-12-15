"""S4, Chapter 10, fig:kgl-mixed. 2 km 350 m is 2350 m. (a) A bar of 2350 m cut into 1000 m, 1000 m and 350 m. (b) A
place value chart with the digits 2, 3, 5, 0 of 2350: the thousands place holds the kilometres, and the last three
places hold the metres.

Method: the parts come from divmod(2350, 1000) = (2, 350); the chart digits come from str(2350); the code checks that
the digit in the thousands place is the number of kilometres and that the other three digits make 350.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s4kit_kgl import FILL, LIGHT, rect  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402
from mhb.figlib.school import bar, kid  # noqa: E402

M = 2350
KM, REST = divmod(M, 1000)
assert (KM, REST) == (2, 350)
DIG = str(M)
assert int(DIG[0]) == KM and int(DIG[1:]) == REST
NAMES = ["Th", "H", "T", "O"]


@figure("s4-kgl-mixed", size=(FULL, 1.9), panels=2, ratios=(1.5, 1), share=False, alt="Two pictures of 2 km 350 m. A bar of 2350 metres is cut into 1000 metres, 1000 metres and 350 metres. A place value chart shows the digits 2, 3, 5 and 0; the thousands place is marked km and the other three places are marked m.")
def mixed(a, b):
    kid(a, "normalsize")
    kid(b)
    u = 0.0021
    bar(a, [1000] * KM + [REST], ["1000\\ \\text{m}"] * KM + ["350\\ \\text{m}"], unit=u, h=0.7,
        total="2350\\ \\text{m}")
    a.brace((KM * 1000 * u, -0.12), (0, -0.12), "2\\ \\text{km}")
    a.caption = "a bar"
    cw, ch = 0.7, 0.62
    for j, (n, d) in enumerate(zip(NAMES, DIG)):
        x = j * cw
        rect(b, x, ch, x + cw, 2 * ch, fill=FILL if j == 0 else LIGHT, width=0.5)
        b.text((x + cw / 2, 1.5 * ch), n, size="normalsize")
        rect(b, x, 0, x + cw, ch, fill="white", width=0.5)
        b.label((x + cw / 2, ch / 2), d, pos="center", size="large")
    rect(b, 0, 0, 4 * cw, 2 * ch, fill=None, width=0.9)
    b.brace((0, 2 * ch + 0.1), (cw, 2 * ch + 0.1), "\\text{km}")
    b.brace((cw, 2 * ch + 0.1), (4 * cw, 2 * ch + 0.1), "\\text{m}")
    b.caption = "a place value chart"
