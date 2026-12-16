"""P2, Chapter 10, fig:ols-opening (index.md). Simulated heights of fathers and sons with two lines.

The data are simulated, not Galton's: 150 pairs from numpy default_rng(10), with the father's height X normal with
mean 175 cm and standard deviation 7 cm, and the son's height 175 + 0.5 (X - 175) + 6.06 Z with Z standard normal, so
both heights have the standard deviation 7 cm and the correlation 0.5. The solid line is the least squares line; the
dashed line is the SD line through the point of means with the slope s_y / s_x. The program checks that the fitted
slope is r s_y / s_x and that it lies between 0.35 and 0.65, and that the SD line is steeper.
"""

import numpy as np
from olskit import fit, line_design

from mhb.figlib import FULL, figure, style

RNG = np.random.default_rng(10)
N = 150
FATHER = 175 + 7 * RNG.standard_normal(N)
SON = 175 + 0.5 * (FATHER - 175) + 6.06 * RNG.standard_normal(N)
B, _, _, _, _ = fit(line_design(FATHER), SON)
MX, MY = FATHER.mean(), SON.mean()
SX, SY = FATHER.std(ddof=1), SON.std(ddof=1)
R = np.corrcoef(FATHER, SON)[0, 1]
assert abs(B[1] - R * SY / SX) < 1e-9 and 0.35 < B[1] < 0.65 and SY / SX > B[1]
assert 150 < FATHER.min() and FATHER.max() < 200 and 150 < SON.min() and SON.max() < 200
print(f"slope {B[1]:.3f} intercept {B[0]:.1f} r {R:.3f} sd line {SY / SX:.3f} means {MX:.1f} {MY:.1f}")

ALT = ("A cloud of 150 points, the height of a father across and the height of his son up, both from 150 to 200 cm. "
       "A solid line rises through the cloud at about half the slope of a dashed line; the two lines cross at the "
       "centre of the cloud.")


@figure("p2-ols-opening", size=(FULL, 2.3), aspect="auto", alt=ALT)
def opening(a):
    a.axes(150, 200, 150, 200, xlabel=r"x\ \text{(cm)}", ylabel=r"y\ \text{(cm)}", xticks=[160, 170, 180, 190],
           yticks=[160, 170, 180, 190], origin=(150, 150), zero="", over=2)
    for x, y in zip(FATHER, SON):
        a.point((x, y), color="muted", r=1.0)
    x0 = MX + (152 - MY) * SX / SY
    a.segment((x0, 152), (198, MY + SY / SX * (198 - MX)), color="ink", width=style.VECTOR, dash="dashed")
    a.segment((152, B[0] + B[1] * 152), (198, B[0] + B[1] * 198), color="accent", width=style.CURVE)
    a.point((MX, MY), color="ink", r=2.0)
    a.label((190, MY + SY / SX * (190 - MX)), r"\text{SD line}", pos="above left", size="scriptsize")
    a.label((194, B[0] + B[1] * 194 - 1), r"\text{least squares line}", pos="below", size="scriptsize",
            color="accent")
