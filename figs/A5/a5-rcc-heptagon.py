"""A5, Chapter 3, fig:rcc-heptagon. The regular heptagon and the numbers eta_k = 2 cos(2 pi k/7).

The chord from zeta^k to zeta^(7-k) is vertical and meets the real axis at eta_k/2. The program checks that
eta_1, eta_2, eta_3 are the roots of x^3 + x^2 - 2x - 1, which has no rational root.
"""

import cmath
import math

from mhb.figlib import figure


def g(x):
    return x ** 3 + x ** 2 - 2 * x - 1


Z = [cmath.exp(2j * math.pi * k / 7) for k in range(7)]
ETA = [2 * math.cos(2 * math.pi * k / 7) for k in (1, 2, 3)]
assert all(abs(g(e)) < 1e-12 for e in ETA)
assert abs(sum(ETA) + 1) < 1e-12
assert g(1) != 0 and g(-1) != 0
for k in (1, 2, 3):
    assert abs(Z[k].real - Z[7 - k].real) < 1e-12

ALT = ("The unit circle with the seven corners zeta to the k of the regular heptagon, starting at 1 on the right. "
       "Three vertical dashed chords join zeta to the k and zeta to the 7 minus k for k = 1, 2, 3 and cross the real "
       "axis at the marked points eta 1 over 2, eta 2 over 2 and eta 3 over 2.")


@figure("a5-rcc-heptagon", size=(3.0, 2.9), alt=ALT)
def heptagon(c):
    c.segment((-1.3, 0), (1.35, 0), color="ink", width=0.4, arrow="->")
    c.circle((0, 0), 1, color="muted", width=0.5)
    pts = [(z.real, z.imag) for z in Z]
    c.polygon(pts, color="accent", width=1.0)
    for k in (1, 2, 3):
        c.helper(pts[k], pts[7 - k])
        # All three labels sit below right: below left, the label of eta_3/2 lay on the circle.
        c.point((ETA[k - 1] / 2, 0), rf"\tfrac{{\eta_{k}}}{{2}}", pos="below right", r=1.8, size="footnotesize")
    for k, q in enumerate(pts):
        ang = math.degrees(math.atan2(q[1], q[0]))
        # The label 1 goes above right, off the real axis.
        c.point(q, r"1" if k == 0 else rf"\zeta^{{{k}}}" if k > 1 else r"\zeta", pos=40 if k == 0 else ang,
                color="accent", r=2.2,
                lcolor="ink", size="footnotesize")
