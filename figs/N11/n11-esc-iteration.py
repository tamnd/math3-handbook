"""N11, Chapter 6, fig:esc-iteration. The recursion phi(R/4) = phi(R)/16 + R at the radii 4^-k, phi(1) = 4.

The program checks that 4^k phi(4^-k) goes to the fixed point 16/3 of y -> y/4 + 4.
"""

import math

from mhb.figlib import FULL, figure

PHI = [4.0]
for K in range(6):
    PHI.append(PHI[-1] / 16 + 4.0 ** -K)
assert abs(4 ** 6 * PHI[6] - 16 / 3) < 1e-3 and PHI[1] == 1.25

ALT = ("Logarithmic axes; r from 4^-6 to 1. Seven dots go down to the left. At the right the dots start at the value "
       "4 close to a steep dashed line, and from the second dot on they lie on a dotted line that is half as steep.")


@figure("n11-esc-iteration", size=(FULL * 0.85, 2.3), aspect="auto", alt=ALT)
def draw(c):
    lg = lambda t: math.log(t, 4)  # noqa: E731
    c.axes(-6.3, 0.2, -7, 1.6, xlabel="r", ylabel=r"\varphi(r)", origin=(-6.3, -7), xticks=[-6, -4, -2, 0],
           xticklabels=["4^{-6}", "4^{-4}", "4^{-2}", "1"], yticks=[-6, -4, -2, 0],
           yticklabels=["4^{-6}", "4^{-4}", "4^{-2}", "1"], over=0.25)
    c.segment((0.2, 1.4), (-3.9, 1 - 7.8), color="muted", width=0.9, dash="dashed")
    c.segment((0.2, lg(16 / 3) + 0.2), (-6.2, lg(16 / 3) - 6.2), color="ink", width=0.9, dash="dotted")
    for k, v in enumerate(PHI):
        c.point((-k, lg(v)), color="accent", r=2.2)
    c.label((-3.2, -6.2), r"4 r^2", pos="right", size="footnotesize", gap=5)
    c.label((-4.6, -2.3), r"\tfrac{16}{3} \, r", pos="center", size="footnotesize")
