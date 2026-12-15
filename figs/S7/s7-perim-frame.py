"""S7, Chapter 5, fig:perim-frame. A photo 20 cm long and 15 cm high in a frame 2 cm wide. The outside of the frame
is 20 + 2 + 2 = 24 cm long and 15 + 2 + 2 = 19 cm high, so its perimeter is 2 x (24 + 19) = 86 cm. The edge of
the photo is 2 x (20 + 15) = 70 cm.

Method: the outer corners come from the photo and the width of the frame; asserts check 24, 19, 86 and 70.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_perim import LIGHT, SHADE, kid, perimeter, rect  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

PL, PH, F = 20, 15, 2
OL, OH = PL + 2 * F, PH + 2 * F
assert (OL, OH) == (24, 19)
assert perimeter([(0, 0), (OL, 0), (OL, OH), (0, OH)]) == 86 and perimeter([(0, 0), (PL, 0), (PL, PH), (0, PH)]) == 70


@figure("s7-perim-frame", size=(WIDE, 2.6), alt="A photo 20 centimetres long and 15 centimetres high in a frame 2 centimetres wide. The outside of the frame is 24 centimetres long and 19 centimetres high.")
def frame(c):
    kid(c, "normalsize")
    rect(c, 0, 0, OL, OH, fill=SHADE, width=1.2)
    rect(c, F, F, F + PL, F + PH, fill="white", width=0.8)
    c.polygon([(F, F), (F + 7, F + 6), (F + 11, F + 3), (F + 15, F + 7), (F + PL, F + 3), (F + PL, F)],
              fill=LIGHT, color="accent", width=0.6)
    c.circle((F + 15, F + 12), 1.4, fill=LIGHT, color="accent", width=0.6)
    c.label((F + PL / 2, F + PH), "20\\text{ cm}", pos="below", gap=3, size="small")
    c.label((F, F + PH / 2), "15\\text{ cm}", pos="right", gap=3, size="small")
    c.arrow((OL / 2 + 4, OH), (OL / 2 + 4, OH - F), both=True, width=0.6)
    c.text((OL / 2 + 4.4, OH - F / 2), "2 cm", pos="right", size="small")
    c.arrow((0, -1.2), (OL, -1.2), both=True, width=0.6)
    c.label((OL / 2, -1.2), "24\\text{ cm}", pos="below", gap=2)
    c.arrow((OL + 1.2, 0), (OL + 1.2, OH), both=True, width=0.6)
    c.label((OL + 1.2, OH / 2), "19\\text{ cm}", pos="right", gap=2)
