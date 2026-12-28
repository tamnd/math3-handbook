"""G14, Chapter 7, fig:rrsf-frobenius. The diagonal and the graph of the Frobenius morphism for q = 3 on the affine line.

The picture has the real curves y = x and y = x^3. They meet where x^3 = x, so in -1, 0, 1, the elements of F_3.
"""

import numpy as np

from mhb.figlib import WIDE, figure

FIXED = [x for x in range(-5, 6) if x ** 3 == x]
assert FIXED == [-1, 0, 1] and sorted(x % 3 for x in FIXED) == [0, 1, 2]
K, B, H, V = 1.15, 1.28, 0.55, -0.62                                 # scale, half side, height of F_1, place of F_2
W = B * K
ROOT = np.cbrt(H)
assert abs(ROOT ** 3 - H) < 1e-12 and abs(V ** 3) < B

ALT = ("A square with the diagonal Delta and the cubic curve Gamma. They cross in three marked points. A dashed horizontal "
       "line F_1 meets Gamma in one point, marked with the multiplicity 3. A dashed vertical line F_2 meets Gamma in one "
       "point, marked with 1.")


@figure("g14-rrsf-frobenius", size=(WIDE, 2.9), alt=ALT)
def frobenius(c):
    c.polyline([(-W, -W), (W, -W), (W, W), (-W, W), (-W, -W)], color="muted", width=0.8)
    c.segment((-W, -W), (W, W), color="series2", width=1.4)
    x = np.linspace(-np.cbrt(B), np.cbrt(B), 121)
    c.polyline([(K * u, K * u ** 3) for u in x], color="series1", width=1.4)
    c.segment((-W, K * H), (W + 0.0, K * H), color="muted", width=1.0, dash="dashed")
    c.segment((K * V, -W), (K * V, W), color="muted", width=1.0, dash="dashed")
    for u in FIXED:
        c.point((K * u, K * u), color="ink", r=2.8)
    c.point((K * ROOT, K * H), color="series1", hollow=True, r=2.6)
    c.label((K * ROOT + 0.05, K * H - 0.03), "3", pos="below right", size="small", color="series1")
    c.point((K * V, K * V ** 3), color="series1", hollow=True, r=2.6)
    c.label((K * V - 0.03, K * V ** 3 + 0.03), "1", pos="above left", size="small", color="series1")
    c.label((W, K * H), "F_1", pos="right", size="small", color="muted")
    c.label((K * V, W), "F_2", pos="above", size="small", color="muted")
    c.label((W, W), r"\Delta", pos="right", size="small", color="series2")
    c.label((K * np.cbrt(B) - 0.02, W), r"\Gamma", pos="above", size="small", color="series1")
    c.label((0, -W), r"\overline{C}", pos="below", size="small")
    c.label((-W, 0), r"\overline{C}", pos="left", size="small")
