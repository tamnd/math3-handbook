"""S4, Chapter 9, fig:prime-break-arrays. Three numbers of tiles. 9 tiles make a square of 3 rows of 3, so 9 = 3 x 3.
21 tiles make 3 rows of 7, so 21 = 3 x 7. 17 tiles make only one row: 17 is prime and does not break up.

Method: the code checks 3 x 3 = 9 and 3 x 7 = 21 with prime factors, and that shapes(17) is only 1 x 17.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s4kit_prime import LIGHT, is_prime, shapes, tiles  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402
from mhb.figlib.school import kid  # noqa: E402

assert 3 * 3 == 9 and 3 * 7 == 21 and is_prime(3) and is_prime(7)
assert shapes(17) == [(1, 17)]
U = 0.3


@figure("s4-prime-break-arrays", size=(FULL, 1.9), alt="Three groups of tiles. Nine tiles in 3 rows of 3: 9 is 3 times 3. Twenty one tiles in 3 rows of 7: 21 is 3 times 7. Seventeen tiles in one row: 17 is prime.")
def arrays(c):
    kid(c, "normalsize")
    tiles(c, 3, 3, at=(0, 0), u=U)
    c.label((1.5 * U, -3 * U - 0.3), "9 = 3 \\times 3", pos="center")
    x = 3 * U + 1.6
    tiles(c, 3, 7, at=(x, 0), u=U)
    c.label((x + 3.5 * U, -3 * U - 0.35), "21 = 3 \\times 7", pos="center")
    y = -3 * U - 1.0
    tiles(c, 1, 17, at=(0, y), u=U, fill=LIGHT)
    c.text((17 * U + 0.3, y - U / 2), "17: one row only", pos="right")
