"""S5, Chapter 8, fig:of-metre. A strip of 1 m = 100 cm cut into 4 equal parts of 25 cm; 3 parts are shaded, and a
brace under them reads 75 cm.

Method: 100 / 4 = 25 and 3 x 25 = 75; the program checks this.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s5 import bar_model, kid  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

CM, N, K = 100, 4, 3
assert CM % N == 0 and K * (CM // N) == 75


@figure("s5-of-metre", size=(FULL, 1.5), alt="A strip of one metre cut into four equal parts of 25 centimetres. Three parts are shaded, and a brace under them reads 75 centimetres.")
def metre(c):
    kid(c)
    bar_model(c, [CM // N] * N, labels=["25\\,\\mathrm{cm}"] * N, unit=0.065, h=0.8, shade=set(range(K)),
              total="1\\,\\mathrm{m} = 100\\,\\mathrm{cm}", under=[(0, K, "75\\,\\mathrm{cm}")])
