"""N9, Chapter 1, fig:pcl-radius. The loss of radius in the proof of thm:pcl-kovalevskaya, for k = 5.

For n = 1 the polydiscs are discs about 0. The picture shows a sector of the circles of the radii r_i = R - i delta/k
with R = 1, delta = 0.6. The bound for L^i u_0 holds on the disc of radius r_i. The program checks that the k steps have
equal length and end at R - delta, and the bound k^k <= e^k k! for k <= 50.
"""

import math

from mhb.figlib import WIDE, figure

R, DELTA, K = 1.0, 0.6, 5
RADII = [R - i * DELTA / K for i in range(K + 1)]
assert abs(RADII[-1] - (R - DELTA)) < 1e-12
assert all(abs(RADII[i] - RADII[i + 1] - DELTA / K) < 1e-12 for i in range(K))
assert all(k * math.log(k) <= k + math.lgamma(k + 1) for k in range(1, 51))

ALT = ("A sector of six circles about 0 with equally spaced radii from R minus delta to R. The outermost arc carries "
       "u_0, the next ones L u_0, L^2 u_0, up to L^5 u_0 on the innermost arc. A brace marks the total loss delta, and "
       "a small brace marks one step delta/5.")
HALF = 17


@figure("n9-pcl-radius", size=(WIDE, 2.25), aspect="equal", alt=ALT)
def radius(c):
    c.view(-0.05, 1.14, -0.38, 0.40)
    a = math.radians(HALF)
    c.region([(0, 0)] + [(RADII[-1] * math.cos(-a + 2 * a * i / 40), RADII[-1] * math.sin(-a + 2 * a * i / 40))
                         for i in range(41)], color="accent")
    c.path([(0, 0), (1.09, 0)], color="ink", width=0.5, arrow="->")
    c.point((0, 0), label="0", pos="below", size="footnotesize")
    for i, r in enumerate(RADII):
        c.arc((0, 0), r, -HALF, HALF, color="accent" if i in (0, K) else "ink", width=1.4 if i in (0, K) else 0.8)
        name = "u_0" if i == 0 else "L u_0" if i == 1 else f"L^{i} u_0"
        c.label((r * math.cos(a), r * math.sin(a)), name, pos="above", size="scriptsize", gap=3)
    c.label((R, 0), "R", pos="below right", size="footnotesize", gap=3)
    c.label((RADII[-1], 0), r"R - \delta", pos="below left", size="footnotesize", gap=3)
    c.brace((RADII[1], 0.03), (RADII[0], 0.03), label=r"\delta/5", size="scriptsize")
    y = -math.sin(a) * R - 0.02
    c.brace((R * math.cos(a), y), (RADII[-1] * math.cos(a), y), label=r"\delta", size="footnotesize")
