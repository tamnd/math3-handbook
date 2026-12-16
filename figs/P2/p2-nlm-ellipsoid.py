"""P2, Chapter 12, fig:nlm-ellipsoid (08-nlm-ellipsoids.md). The confidence ellipse of the spring and two rectangles.

The ellipse is {b : (b - beta-hat)^T X^T X (b - beta-hat) <= 2 s^2 F_{2,3,0.05}} with beta-hat = (1.3, 0.9),
s^2 = 1.9/3 and F_{2,3,0.05} = 9.552. The Scheffe rectangle is beta-hat_j -+ 4.371 se_j and the Bonferroni rectangle
beta-hat_j -+ 4.177 se_j (ex:nlm-three-intervals). The program checks F by integration, the half-axes 3.78 and
0.452, that the Scheffe rectangle touches the ellipse on all four sides, and that the Bonferroni corners (+, +) and (-, -) lie far
outside the ellipse while the other two lie inside it.
"""

import math

import numpy as np
from nlmkit import SPRING, SY, ellipse, f_pdf, ols, tail

from mhb.figlib import FULL, figure, style

B, E = ols(SPRING, SY)
S2 = E @ E / 3
FC = 9.552
assert abs(tail(lambda x: f_pdf(x, 2, 3), FC, n=40001) - 0.05) < 2e-4
XTX = SPRING.T @ SPRING
K = 2 * S2 * FC
assert np.allclose(sorted(np.sqrt(K / np.linalg.eigvalsh(XTX))), [0.452, 3.78], atol=5e-3)
G = np.linalg.inv(XTX)
SE = np.sqrt(S2 * np.diag(G))
SCH, BON = math.sqrt(2 * FC), 4.177
assert abs(SCH - 4.371) < 1e-3
PTS = np.array(ellipse(B, G, K, n=20000))
assert np.allclose(PTS.max(0), B + SCH * SE, atol=1e-4) and np.allclose(PTS.min(0), B - SCH * SE, atol=1e-4)
for s in (1, -1):
    d, f = s * BON * SE, s * BON * SE * np.array([1, -1])
    assert d @ XTX @ d > 10 * K and f @ XTX @ f < K
ALT = ("A long thin ellipse tilted down to the right, centred at (1.3, 0.9) in the plane of intercept and slope. A "
       "dashed rectangle touches it on all four sides. A slightly smaller dotted rectangle has two corners far outside "
       "the ellipse.")


def rect(a, m, **kw):
    lo, hi = B - m * SE, B + m * SE
    a.polygon([(lo[0], lo[1]), (hi[0], lo[1]), (hi[0], hi[1]), (lo[0], hi[1])], **kw)


@figure("p2-nlm-ellipsoid", size=(FULL, 2.5), aspect="auto", alt=ALT)
def ell(a):
    a.axes(-3, 5.5, -0.5, 2.3, xlabel=r"\beta_0", ylabel=r"\beta_1", xticks=[-2, 0, 2, 4], yticks=[0, 1, 2],
           origin=(-3, -0.5), zero="", over=0.3)
    a.region(ellipse(B, G, K), color="series1", edge="series1", width=style.CURVE)
    rect(a, SCH, color="series2", width=style.VECTOR, dash="dashed")
    rect(a, BON, color="series3", width=style.VECTOR, dash="dotted")
    a.point(tuple(B), color="ink", r=1.6)
    a.label((B[0] + SCH * SE[0], B[1] + SCH * SE[1]), r"\text{Scheff\'e}", pos="above left", size="footnotesize",
            color="series2")
    a.label((B[0] - BON * SE[0], B[1] - BON * SE[1]), r"\text{Bonferroni}", pos="above right", size="footnotesize",
            color="series3")
