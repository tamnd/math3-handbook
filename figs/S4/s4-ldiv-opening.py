"""S4, Chapter 6, fig:s4-ldiv-opening. On the left, 936 as base ten blocks: 9 hundreds, 3 tens and 6 ones. On the
right, six trays, one for each class, and each tray holds the same share: 1 hundred, 5 tens and 6 ones, which is 156.

Method: the share comes from divmod(936, 6); the program checks that the six shares together give back the 936 on the
left, and that nothing is left over.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s4kit_ldiv import LIGHT, blocks, check, tray  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402
from mhb.figlib.school import kid  # noqa: E402

N, K = 936, 6
Q, R = divmod(N, K)
check("share", (Q, R), (156, 0))
H, T, O = Q // 100, Q // 10 % 10, Q % 10
check("blocks", K * (100 * H + 10 * T + O), N)
U = 0.045


@figure("s4-ldiv-opening", size=(FULL, 2.4), alt="Left: 936 as base ten blocks, 9 hundreds, 3 tens and 6 ones. An arrow points to six trays on the right, and each tray holds 1 hundred, 5 tens and 6 ones.")
def opening(c):
    kid(c)
    s = 10 * U + 0.06
    for i in range(9):
        blocks(c, (i % 3) * s, 1.0 - (i // 3) * s + 0.6, h=1, u=U)
    blocks(c, 3 * s + 0.05, 1.6 - s, t=3, o=6, u=U)
    c.label((1.0, -0.25), "936", pos="center", size="Large")
    c.arrow((2.55, 0.9), (3.15, 0.9), color="ink", width=0.9)
    w, h = 1.15, 0.62
    for k in range(K):
        x, y = 3.35 + (k % 3) * (w + 0.12), 0.95 - (k // 3) * (h + 0.4)
        tray(c, x, y, w, h, fill=LIGHT)
        blocks(c, x + 0.07, y + 0.08, h=H, t=T, o=O, u=U, ones_per_col=3)
    c.label((3.35 + 1.5 * w + 0.12, -0.25), "156", pos="center", size="Large")
