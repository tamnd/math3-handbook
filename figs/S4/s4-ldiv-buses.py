"""S4, Chapter 6, fig:s4-ldiv-buses. 150 children and buses with 32 seats. Four buses are full, and a fifth bus
takes the 22 children who are left, with 10 empty seats.

Method: divmod(150, 32) = (4, 22); each bus is drawn with 32 seats, and the program checks that the filled seats are
150 in all.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s4kit_ldiv import LIGHT, DARK, check  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402
from mhb.figlib.school import kid  # noqa: E402

N, S = 150, 32
Q, R = divmod(N, S)
check("buses", (Q, R), (4, 22))
FILLED = [S] * Q + [R]
check("children", sum(FILLED), N)


@figure("s4-ldiv-buses", size=(FULL, 1.1), alt="Five buses with 32 seats each. The first four buses are full. The fifth bus has 22 children and 10 empty seats.")
def buses(c):
    kid(c)
    u, w, h = 0.11, 8 * 0.11 + 0.2, 4 * 0.11 + 0.2
    for b, f in enumerate(FILLED):
        x = b * (w + 0.18)
        c.rounded_rect(x, 0, x + w, h, 0.08, color="ink", width=0.7, fill="white")
        for k in range(S):
            sx, sy = x + 0.1 + (k // 4) * u, 0.1 + (k % 4) * u
            c.polygon([(sx, sy), (sx + u * 0.8, sy), (sx + u * 0.8, sy + u * 0.8), (sx, sy + u * 0.8)],
                      color="ink", width=0.3, fill=DARK if k < f else "white")
        for wx in (x + 0.2, x + w - 0.2):
            c.circle((wx, -0.02), 0.07, color="ink", width=0.5, fill=LIGHT)
        c.label((x + w / 2, h + 0.2), str(f), pos="center", size="normalsize")
