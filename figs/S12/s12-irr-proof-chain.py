"""S12, Chapter 8, fig:irr-proof-chain. The steps of the proof that sqrt(2) is not a fraction, as six boxes in two
rows: the top row goes from left to right, the bottom row from right to left. A dashed arrow from the last box back
to the first box marks the contradiction.

Method: the boxes are placed on a grid of three columns and two rows. The code checks the algebra of the steps with
sample numbers: for p = 2m, the equation p^2 = 2q^2 becomes q^2 = 2m^2, so 4m^2 = 2q^2 for m, q from 1 to 50.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s12kit_irr import LIGHT, MID, box  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

for m in range(1, 51):
    for q in range(1, 51):
        assert ((2 * m) ** 2 == 2 * q * q) == (q * q == 2 * m * m)

STEPS = [r"$\frac{p}{q} = \sqrt{2}$ in simplest form", r"$p^2 = 2q^2$ is even", r"$p$ is even: $p = 2m$",
         r"$q^2 = 2m^2$ is even", r"$q$ is even", r"$\frac{p}{q}$ is not in simplest form"]
XS = [1.7, 5.0, 8.3]
YS = [1.3, 0.0]
BW, BH = 3.0, 0.7
POS = [(XS[0], YS[0]), (XS[1], YS[0]), (XS[2], YS[0]), (XS[2], YS[1]), (XS[1], YS[1]), (XS[0], YS[1])]


@figure("s12-irr-proof-chain", size=(FULL * 0.95, 1.3), alt="Six boxes in two rows joined by arrows. Top row: p over q equals root 2 in simplest form; p squared equals 2 q squared is even; p is even, p equals 2m. Bottom row from right to left: q squared equals 2 m squared is even; q is even; p over q is not in simplest form. A dashed arrow from the last box to the first box says contradiction.")
def proof_chain(c):
    for k, ((x, y), t) in enumerate(zip(POS, STEPS)):
        box(c, x, y, BW, BH, t, fill=MID if k in (0, 5) else LIGHT, math=False)
    for (x0, y0), (x1, y1) in zip(POS, POS[1:]):
        if y0 == y1:
            s = 1 if x1 > x0 else -1
            c.arrow((x0 + s * BW / 2, y0), (x1 - s * BW / 2, y1))
        else:
            c.arrow((x0, y0 - BH / 2), (x1, y1 + BH / 2))
    c.arrow((XS[0], YS[1] + BH / 2), (XS[0], YS[0] - BH / 2), color="accent", dash="dashed")
    c.text((XS[0] - BW / 2 - 0.1, (YS[0] + YS[1]) / 2), "contradiction", pos="left", color="accent",
           size="footnotesize")
